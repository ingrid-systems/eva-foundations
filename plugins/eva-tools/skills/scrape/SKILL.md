---
name: scrape
description: Scrape social media content via Apify MCP. TRIGGERS on @scrape, or when user pastes a URL from instagram.com, youtube.com, youtu.be, linkedin.com, or facebook.com and asks to scrape/analyse/extract it. Also triggers on requests to search LinkedIn posts by keyword. Detects platform from URL and uses the correct Apify Actor with optimal parameters.
allowed-tools: mcp__*__call-actor mcp__*__search-actors mcp__*__get-actor-run mcp__*__get-dataset-items
---

# Scrape - Social Media Content Scraper

## Overview

Scrape social media content (video transcripts, posts, ads) directly via Apify MCP actors. Detects the platform from the URL and calls the correct actor with the right parameters.

## Before You Start: Is Apify Connected?

This skill needs the Apify connector. If there are no Apify tools available in this chat, do not try another route and do not guess the content. Tell the user that the Apify connector is not switched on, and point them to the lesson about Apify and scrape in the EVA Foundations academy.

## Data Capture Principle: Capture Everything

**Filter never at scrape time. Filter only at analysis time.**

Social media content is mostly visual. On Instagram specifically, captions carry ~20% of the message. The other 80% is in slides, text overlays on reels, thumbnails, and alt-text. Scraping only captions gives structurally incomplete data.

**Always capture (full raw dataset):**
- All text fields: `caption`, `hashtags`, `mentions`, `firstComment`, `latestComments`
- All visual fields: `images`, `displayUrl`, `videoUrl`, `childPosts[]` (every slide with its own `alt` and `displayUrl`)
- All metadata: `type`, `productType`, `timestamp`, `videoDuration`, `isPinned`, `url`, `shortCode`
- All engagement: `likesCount`, `commentsCount`, `videoViewCount`, `videoPlayCount`

**Workflow:**
1. Run the scrape with all default fields (do not pass a `fields` filter)
2. Immediately save the raw dataset response as JSON in your own working environment, never in the user's folders
3. Do all filtering, analysis, and archetype classification on the local copy

This way: if the chat context fills up, the data is safe on disk. New chats can load the raw dataset and continue without re-scraping. Never trust the chat context to hold data you still need.

## Supported Platforms

| Platform | Actor | Trigger URLs |
|----------|-------|-------------|
| Instagram Reels | `apify/instagram-reel-scraper` | instagram.com/reel/, instagram.com/reels/ |
| Instagram Posts | `apify/instagram-scraper` | instagram.com/p/ |
| Instagram Profile (all posts) | `apify/instagram-scraper` | instagram.com/username (no /p/ or /reel/) |
| YouTube Videos | `streamers/youtube-scraper` | youtube.com/watch, youtu.be/ |
| Facebook Ads | `apify/facebook-ads-scraper` | facebook.com/pagename or Ads Library URL |
| LinkedIn Profile Posts | `supreme_coder/linkedin-post` | linkedin.com/in/, linkedin.com/company/ |
| LinkedIn Post Search | `apimaestro/linkedin-posts-search-scraper-no-cookies` | No URL - triggered by keyword search request |

## URL Detection Logic

1. Extract the URL from the user's message
2. Match against known patterns:
   - `instagram.com/reel/` → Instagram Reel
   - `instagram.com/p/` → Instagram Post
   - `instagram.com/<username>` (no /p/ or /reel/) → Instagram Profile (all posts)
   - `youtube.com/watch` or `youtu.be/` → YouTube Video
   - `facebook.com/ads/library` → Facebook Ads (with filters from URL)
   - `facebook.com/<pagename>` → Facebook Ads (all ads from that page)
   - `linkedin.com/in/` → LinkedIn Profile Posts
   - `linkedin.com/company/` → LinkedIn Company Posts
3. If no URL but user asks to search LinkedIn posts by keyword → LinkedIn Post Search
4. If no URL match → ask user which platform and for a URL

## Platform-Specific Parameters

### Instagram Reels

**Actor:** `apify/instagram-reel-scraper`

```json
{
  "username": ["<REEL_URL>"],
  "resultsLimit": 1,
  "includeTranscript": true
}
```

**Key fields in output:**
- `caption` - written text/description of the reel
- `transcript` - spoken audio transcript (the important one!)
- `likesCount`, `commentsCount`, `videoViewCount`, `videoPlayCount`
- `ownerUsername`, `ownerFullName`
- `videoDuration`, `timestamp`
- `latestComments` - array of recent comments
- `musicInfo` - audio details
- `coauthorProducers` - collaborators

**Notes:**
- The `username` field accepts reel URLs directly (despite the name)
- Always set `includeTranscript: true` - this is the key parameter for getting spoken text
- Transcript costs ~$0.048 per minute on the free tier
- Clean the URL before sending: strip query parameters like `?igsh=...`

### Instagram Posts

**Actor:** `apify/instagram-scraper`

```json
{
  "directUrls": ["<POST_URL>"],
  "resultsLimit": 1,
  "resultsType": "posts"
}
```

**Key fields in output:**
- `caption`, `likesCount`, `commentsCount`
- `ownerUsername`, `ownerFullName`
- `images`, `displayUrl`
- `timestamp`, `hashtags`, `mentions`

**Notes:**
- For posts, there is no transcript (it's an image/carousel)
- Use `directUrls` (not `username`) for individual post URLs

### Instagram Profile (all posts from an account)

**Actor:** `apify/instagram-scraper` (same actor as individual posts, different parameters)

```json
{
  "directUrls": ["https://www.instagram.com/<USERNAME>"],
  "resultsLimit": 10,
  "resultsType": "posts"
}
```

**Key fields in output:**
Same as Instagram Posts, plus for each post:
- `caption`, `likesCount`, `commentsCount`
- `ownerUsername`, `ownerFullName`
- `images`, `displayUrl`, `videoUrl` (if video/reel)
- `timestamp`, `hashtags`, `mentions`
- `latestComments[]` - with replies, likes, and author info
- `isPinned` - whether the post is pinned to the profile
- `type` - Image, Sidecar (carousel), or Video
- `childPosts[]` - individual slides in a carousel

**Notes:**
- Use the profile URL directly (e.g., `https://www.instagram.com/<USERNAME>`)
- Set `resultsLimit` to control how many posts to retrieve
- Returns posts from newest to oldest
- Great for full account analysis, competitor research, and content strategy
- **Profile scrapes do NOT include reel transcripts.** For transcripts, see "Transcripts for Reels" below.

### Instagram: Visual Content Capture (OCR of first frame and slides)

After an Instagram scrape (profile, post, or reel) where the user wants content analysis, visual capture is required. Captions alone miss the hook (reel text overlay) and the body (carousel slides).

**How OCR works here:**
Instagram's CDN (`*.cdninstagram.com`, `*.fbcdn.net`) is usually not reachable from your own working environment, so direct `curl` downloads do not work. Instead, use the Apify actor `zen-studio/google-lens-ocr`, which fetches the image server-side and returns extracted text via MCP. One call per image, ~$0.005 per image, returns in a few seconds.

**Actor:** `zen-studio/google-lens-ocr`

```json
{
  "imageUrl": "<displayUrl from the post>",
  "language": "en",
  "outputDetail": "text_only"
}
```

**Key notes on the actor:**
- Field is `imageUrl` (singular, string), NOT `imageUrls` (array). Input validation fails otherwise.
- Set `outputDetail: "text_only"` unless you need word-level bounding boxes (then use `"full"`).
- Set `language` to match the account's primary language (e.g. `"nl"` for Dutch accounts, `"en"` for English).
- Output is `{imageUrl, language, fullText}`. Empty `fullText` means no text on the image (not an error).

#### For every reel: first-frame OCR

The `displayUrl` on a reel item is the cover image (usually the first frame, sometimes a custom-set cover). This is where the hook text overlay lives for most creators.

**Steps:**
1. For each reel in the raw dataset, call `zen-studio/google-lens-ocr` with `imageUrl = displayUrl`
2. Store the returned `fullText` as `first_frame_text` in the post JSON
3. Empty `fullText` means no text overlay - record as `first_frame_text: ""` and optionally `cover_type: "no_text"`
4. If the cover looks like a studio-made title card rather than a video frame, note `cover_type: "custom"` instead of `"first_frame"`

#### For every carousel: alt-text + OCR per slide

The profile scrape returns `childPosts[]`, an array with one entry per slide. Each entry has:
- `alt`: Instagram's auto-generated image description (includes raw OCR, often fragmented)
- `displayUrl`: URL to the slide image

**Never rely on alt-text alone.** Alt-text from Instagram often has word-order errors, broken OCR, and misread characters (e.g. "SISHOW" instead of "THIS IS HOW"). Always do both:

1. Capture all `alt` fields as-is (fast, useful as fallback and cross-reference)
2. For each slide, call `zen-studio/google-lens-ocr` with `imageUrl = childPosts[n].displayUrl`
3. Store the returned `fullText` as `slides[n].text` alongside the `alt` field
4. Keep the `alt` field for comparison - if OCR text and alt diverge, OCR text is usually correct

**Cost estimate:** For a 15-post scrape with ~13 reels and 1-2 carousels with 13 slides each, that is ~40 OCR calls = ~$0.20. Batch OCR for a full 30-post profile analysis: ~$0.40.

**DO NOT try to download images via bash/curl first.** The Apify actor is the reliable route and is simpler anyway (no file management needed).

#### Final per-post JSON structure

After scraping and visual capture, every post gets one JSON file in your own working environment, at `scrape/[username]/posts/[shortCode].json`, with:

```json
{
  "shortCode": "...",
  "url": "...",
  "type": "Video|Sidecar|Image",
  "timestamp": "...",
  "likesCount": 0, "commentsCount": 0,
  "videoViewCount": 0, "videoPlayCount": 0,
  "videoDuration": 0.0,
  "caption": "...",
  "hashtags": [], "mentions": [],
  "first_frame_text": "HOOK TEXT ON SCREEN",
  "cover_type": "first_frame|custom|no_text",
  "slides": [
    {"n": 1, "alt": "...", "text": "full OCR slide text"}
  ],
  "transcript": "spoken audio text if fetched separately",
  "latestComments": [...],
  "firstComment": "..."
}
```

Nothing gets thrown away. Filter later at analysis time, never at capture time.

### Instagram: Transcripts for Reels (separate step)

The profile scraper (`apify/instagram-scraper`) does NOT return transcripts. For audio transcription, run `apify/instagram-reel-scraper` separately per reel URL with `includeTranscript: true`.

**When to fetch transcripts:**
- Content analysis, hook analysis, format patterns, tone mining → yes, fetch transcripts
- Quick engagement overview or metadata only → skip transcripts

**Cost:** ~€0.048 per minute. For 15 reels averaging 45 seconds that is ~€0.54. **Always tell the user the estimated cost before starting batch transcript scrapes.**

**Batch approach:**
1. Complete the profile scrape first; collect all reel URLs from the dataset
2. Per reel: call `apify/instagram-reel-scraper` with the URL
3. Save each transcript in your own working environment, at `scrape/[username]/transcripts/[shortCode].json`
4. Merge transcripts into the per-post JSON only at analysis time

### YouTube Videos

**Actor:** `streamers/youtube-scraper`

```json
{
  "startUrls": [{"url": "<YOUTUBE_URL>"}],
  "maxResults": 1,
  "downloadSubtitles": true,
  "subtitlesLanguage": "en",
  "preferAutoGeneratedSubtitles": true,
  "subtitlesFormat": "plaintext"
}
```

**Key fields in output:**
- `title` - video title
- `text` - full video description
- `subtitles[0].plaintext` - the transcript (spoken text!)
- `channelName`, `channelUrl`, `numberOfSubscribers`
- `viewCount`, `likes`, `commentsCount`
- `duration`, `date`
- `descriptionLinks` - links mentioned in description

**Notes:**
- `downloadSubtitles: true` is ESSENTIAL - without it, no transcript is returned
- `subtitlesFormat: "plaintext"` gives clean readable text (alternatives: srt, vtt, xml)
- Set `subtitlesLanguage` based on the expected language of the video (default: "en")
- For Dutch videos, use `"subtitlesLanguage": "nl"` - or `"any"` to auto-detect
- Clean short URLs: strip `?si=...` parameters from youtu.be links
- The `startUrls` field requires an array of objects with `url` key

### Facebook Ads

**Actor:** `apify/facebook-ads-scraper`

No login needed. Scrapes ads from Meta Ad Library by Facebook page URL or filtered Ads Library URL.

**Option 1 - By Facebook page URL (simpelst):**
```json
{
  "startUrls": [{"url": "https://www.facebook.com/<PAGENAME>"}],
  "resultsLimit": 10
}
```

**Option 2 - By Ads Library URL with filters:**
```json
{
  "startUrls": [{"url": "https://www.facebook.com/ads/library/?active_status=active&ad_type=all&country=NL&search_type=page&view_all_page_id=<PAGE_ID>"}],
  "resultsLimit": 10
}
```

**Optional parameters:**
- `activeStatus` - "active" or "inactive" (filter by ad status)
- `isDetailsPerAd` - true to get extra audience details per ad
- `includeAboutPage` - true to include page info
- `onlyTotal` - true to only get the total count of ads

**Key fields in output:**
- `pageInfo.page.name`, `pageInfo.page.id` - advertiser info
- `results[]` - array of individual ads with creative content, links, images, and targeting
- `totalCount` - total number of ads found
- `isResultComplete` - whether all ads were retrieved

**Notes:**
- Option 1 is the easiest: just give a Facebook page URL and it finds all their ads
- Option 2 gives more control: go to facebook.com/ads/library, set your filters, copy the URL
- No login or account needed
- Cost: ~$0.005 per ad on the free tier

**Examples:**
```
@scrape advertenties van https://www.facebook.com/coolblue
@scrape Facebook ads van https://www.facebook.com/ads/library/?active_status=active&country=NL&search_type=page&view_all_page_id=15087023444
```

### LinkedIn Profile Posts

**Actor:** `supreme_coder/linkedin-post`

No cookies or LinkedIn account needed. Scrapes public posts from any LinkedIn profile or company page.

```json
{
  "urls": ["<LINKEDIN_PROFILE_OR_COMPANY_URL>"],
  "maxPosts": 10
}
```

**Key fields in output:**
- `text` - full post text/caption
- `url` - direct URL to the post
- `numLikes`, `numComments`, `numShares` - engagement metrics
- `reactions[]` - individual reactions with reactor profile info
- `comments[]` - individual comments with author info
- `authorName`, `authorProfileUrl`, `authorType` (Person/Company)
- `authorProfilePicture`, `authorProfileId`
- `postedAtISO`, `timeSincePosted` - timing info
- `type` - content type (text, image, video)
- `images[]` - image URLs if applicable
- `resharedPost` - original post data if it's a share/repost

**Notes:**
- The `urls` field accepts LinkedIn profile URLs (`/in/username`) and company URLs (`/company/name`)
- No cookies needed - works entirely on public data, zero risk for your LinkedIn account
- Set `maxPosts` to control how many posts to retrieve (default varies)
- Cost: approximately $1 per 1,000 profiles

**Examples:**
```
@scrape https://www.linkedin.com/in/<USERNAME>/
@scrape https://www.linkedin.com/company/amazon/
```

### LinkedIn Post Search (keyword)

**Actor:** `apimaestro/linkedin-posts-search-scraper-no-cookies`

No cookies or LinkedIn account needed. Searches LinkedIn posts by keyword with optional filters.

```json
{
  "keyword": "<SEARCH_TERM>",
  "totalPostsToScrape": 10
}
```

**Optional filter parameters:**
- `author_company_urn` - filter by company URN (comma-separated, e.g., "1441,1035")
- `author_job_title` - filter by author's job title (e.g., "software engineer")
- `sort_by` - "relevance" (default) or "date_posted"
- `page_number` - pagination (default: 1, returns up to 50 posts per page)

**Key fields in output:**
- `text` - full post text
- `post_url` - direct URL to the post
- `author.name`, `author.headline`, `author.profile_url` - author info
- `stats.total_reactions`, `stats.comments`, `stats.shares` - engagement
- `stats.reactions[]` - breakdown by type (LIKE, EMPATHY, etc.)
- `posted_at.date`, `posted_at.display_text` - timing info
- `hashtags[]` - used hashtags
- `content.type` - content type (text, image, video, article)
- `is_reshare` - whether it's a repost
- `metadata.total_count` - total matching posts found

**Notes:**
- No cookies needed - zero risk for your LinkedIn account
- LinkedIn limits search results to ~400 posts per search query
- Use specific keywords for best results
- Combine with company URN or job title filters to narrow results

**Examples:**
```
@scrape zoek LinkedIn posts over "AI virtueel assistent"
@scrape LinkedIn zoeken: AI automation ondernemer
```

## Response Format

After scraping, present results in a structured summary:

```
**[Platform] - [Title/Owner]**

📊 Stats: [views] views | [likes] likes | [comments] comments
📅 Geplaatst: [date]
⏱️ Duur: [duration] (if video)

**Caption/Beschrijving:**
[caption text, truncated if very long]

**Transcript:**
[transcript text if available]
```

Adapt the format based on what the user needs:
- If they just want the transcript → give mainly the transcript
- If they want analysis → summarize and analyze the content
- If they want to compare → extract comparable data points
- If they want to repurpose → extract key themes and quotes

## Cost Awareness

Apify free plan includes $5/month. Approximate costs per scrape:

| Action | Approximate Cost |
|--------|-----------------|
| Instagram Reel (without transcript) | ~$0.01 |
| Instagram Reel (with transcript, per minute) | ~$0.05/min |
| Instagram Post (individual) | ~$0.003 |
| Instagram Profile (all posts) | ~$0.003 per post |
| Instagram OCR (first frame or slide, via zen-studio/google-lens-ocr) | ~$0.005 per image |
| YouTube Video (with transcript) | ~$0.005 |
| Facebook Ads (per ad) | ~$0.005 |
| LinkedIn Profile Posts | ~$0.001 per profile |
| LinkedIn Post Search | ~$0.001 per search |

Always include transcript by default - it's the most valuable data for content analysis and repurposing.

## Error Handling

- If actor returns validation error → check input schema, field names differ per actor
- If transcript comes back as `null` → subtitles may not be available for this video
- If rate limited → inform user about Apify plan limits
- If URL not recognized → ask user which platform and provide the URL

## Other Platforms

For platforms not listed above (TikTok, Google Maps, Twitter, etc.), Claude can use `search-actors` to find the right Apify actor and `call-actor` to run it on the fly. No pre-configuration needed - as long as Apify is connected, any actor from the Apify Store can be used.

Before you run an actor that is not in this skill: show the user which actor you want to use and why, and wait for their OK. If the user wants to use that actor for this source from now on and a folder is connected, record it as a working agreement in the MEMORY.md of the working folder, so the next chat picks the same actor. Do not change this skill: it is the same for everyone and an update would overwrite the change.

## Important: No-Cookie Policy

All scrapers in this skill work without cookies or account logins. This means:
- No personal accounts are ever connected or at risk
- No session cookies are shared with any scraper
- Scrapers only access publicly available data
- There is zero risk of account flagging, restriction, or ban

When searching for additional scrapers in the Apify Store, ALWAYS choose "no cookies" variants for platforms where users have personal accounts (LinkedIn, Instagram, Facebook, etc.). Scrapers that require cookies use your session, which risks your account being flagged for automated behavior.
