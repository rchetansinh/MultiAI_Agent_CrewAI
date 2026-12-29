from crewai_tools import YoutubeChannelSearchTool
from crewai.tools import tool
from youtube_transcript_api import YouTubeTranscriptApi
import scrapetube


# Initilalize the toll with a specific youtube channel to target search

#yt_tool = YoutubeChannelSearchTool(youtube_channel_handle="@krishnaik06")

@tool("YouTube Channel Search")
def yt_tool(query: str) -> str:
    """Searches transcripts of recent videos from @krishnaik06 for the given query."""
    videos = scrapetube.get_channel(channel_username="krishnaik06", limit=5)
    print(video)
    ytt_api = YouTubeTranscriptApi()
    matches = []

    for video in videos:
        video_id = video["videoId"]
        title = video["title"]["runs"][0]["text"]
        try:
            transcript = ytt_api.fetch(video_id)
            text = " ".join(entry.text for entry in transcript)
            if query.lower() in text.lower() or query.lower() in title.lower():
                matches.append(
                    f"Title: {title}\n"
                    f"Link: https://youtube.com{video_id}\n"
                    f"Transcript Snippet: {text[:1500]}..."
                )
        except Exception:
            continue

    return "\n\n---\n\n".join(matches) if matches else "No matching videos found."