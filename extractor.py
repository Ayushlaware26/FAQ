import yt_dlp
import json
import os

def extract_chat(url):
    print(f"\n🔄 Extracting chat from:\n   {url}\n")

    chat_data = []

    ydl_opts = {
        'skip_download': True,          # Don't download the video
        'writesubtitles': True,         # Write subtitles (chat is stored as subtitle)
        'subtitleslangs': ['live_chat'],# Only get live chat
        'outtmpl': 'chat_temp',         # Temp file name
        'quiet': True,
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])

        # yt-dlp saves chat as chat_temp.live_chat.json
        chat_file = "chat_temp.live_chat.json"

        if not os.path.exists(chat_file):
            print(f"❌ No chat file found. Chat replay may be disabled.")
            return []

        # Read and parse the chat file
        with open(chat_file, "r", encoding="utf-8") as f:
            for line in f:
                try:
                    entry = json.loads(line)

                    # Extract chat message actions
                    actions = entry.get("replayChatItemAction", {}).get("actions", [])

                    for action in actions:
                        item = action.get("addChatItemAction", {}).get("item", {})

                        # Regular chat message
                        msg_renderer = item.get("liveChatTextMessageRenderer", {})

                        # Super chat message
                        paid_renderer = item.get("liveChatPaidMessageRenderer", {})

                        renderer = msg_renderer or paid_renderer

                        if renderer:
                            author = renderer.get("authorName", {}).get("simpleText", "Unknown")

                            # Extract message text
                            runs = renderer.get("message", {}).get("runs", [])
                            message = "".join([r.get("text", "") for r in runs])

                            # Timestamp
                            timestamp_usec = int(renderer.get("timestampUsec", 0))
                            seconds = timestamp_usec // 1_000_000

                            hours   = seconds // 3600
                            minutes = (seconds % 3600) // 60
                            secs    = seconds % 60
                            time_text = f"{hours}:{minutes:02}:{secs:02}"

                            # Super chat amount
                            amount = renderer.get("purchaseAmountText", {}).get("simpleText", "")

                            chat_data.append({
                                "Video URL" : url,
                                "Time"      : time_text,
                                "Author"    : author,
                                "Message"   : message,
                                "Type"      : "paid_message" if paid_renderer else "text_message",
                                "Amount"    : amount
                            })

                except (json.JSONDecodeError, KeyError):
                    pass

        # Cleanup temp file
        if os.path.exists(chat_file):
            os.remove(chat_file)

        print(f"✅ Extracted {len(chat_data)} messages.")

    except Exception as e:
        print(f"❌ Error: {e}")

    return chat_data


def extract_multiple(urls):
    all_data = []
    for url in urls:
        data = extract_chat(url)
        all_data.extend(data)
    print(f"\n📊 Total messages extracted: {len(all_data)}")
    return all_data