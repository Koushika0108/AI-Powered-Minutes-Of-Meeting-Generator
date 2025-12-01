import datetime
import whisper
from calendar_helper import add_event_to_calendar
from dateutil import parser  # To handle flexible date parsing

# Load the Whisper model
model = whisper.load_model("base")

# Function to transcribe the audio file
def transcribe_audio(file_path):
    print(f"🎧 Transcribing audio: {file_path}")
    result = model.transcribe(file_path)
    return result["text"]

# Function to extract action items from the transcript
def extract_action_items(transcript):
    action_items = []
    for line in transcript.split("."):
        line = line.strip()
        if "action item" in line.lower() or "by" in line.lower() or "on" in line.lower():
            action_items.append(line)
    return action_items


# Simple summarization (placeholder for advanced summarizer)
def summarize_transcript(transcript):
    summary = transcript[:300]  # Simplified summarization
    return summary

# Enhanced deadline extractor to ensure date is in future
def extract_deadline_from_text(text):
    try:
        parsed_date = parser.parse(text, fuzzy=True)

        # Ensure the parsed date is not in the past
        today = datetime.datetime.today()
        if parsed_date < today:
            parsed_date = parsed_date.replace(year=today.year + 1)

        return parsed_date
    except ValueError:
        return None

# Main function to handle transcription, summarization, and scheduling
def main():
    audio_file = "events.wav"
    print("✅ Loading Whisper model...")

    transcript = transcribe_audio(audio_file)
    print(f"📄 Transcript:\n{transcript}")

    print("🧠 Summarizing transcript...")
    summary = summarize_transcript(transcript)
    print(f"📋 Summary:\n{summary}")

    print("✅ Extracting action items...")
    action_items = extract_action_items(transcript)

    print("📅 Scheduling to Google Calendar (if deadline is mentioned)...")
    for item in action_items:
        deadline_date = None
        if "by" in item or "on" in item:
            date_text = item.split("by")[-1].strip() if "by" in item else item.split("on")[-1].strip()

            print(f"🔎 Checking item: '{item}'")
            print(f"🔍 Trying to parse date from: '{date_text}'")

            deadline_date = extract_deadline_from_text(date_text)

        if deadline_date:
            print(f"📆 Scheduling action item '{item}' on {deadline_date.strftime('%Y-%m-%d')}")
            add_event_to_calendar(title=item, description=item, deadline_date=deadline_date)

if __name__ == "__main__":
    main()
