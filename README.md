# proxy-traffic-analyzer
Python tool for studying proxy chaining, HTTP traffic analysis, Tor circuit rotation, and bot detection evasion techniques.

## What it does
- Fetches proxies from multiple public sources including GeoNode, ProxyScrape, and several GitHub repositories
- Validates proxies against HTTPS endpoints to filter dead or non-functional nodes
- Routes HTTP requests through proxy chains to analyze how platforms respond to traffic from different IP ranges
- Integrates Tor network support with automatic circuit renewal via stem, allowing programmatic IP rotation through the Tor anonymization network
- Implements browser fingerprint spoofing headers to study platform bot detection mechanisms

## How to Use

### Requirements
Before running anything, make sure you have Python 3.10 installed and run this command to install the dependencies:
```
pip install requests[socks]
```

### Step 1 — Run the Proxy Checker
Run `checker.py` first. A small window will pop up asking where you want to get proxies from. You can choose from GitHub repositories, the GeoNode live API, or your own list by pasting proxies into `proxies.txt`. Once you pick a source it will automatically fetch, test, and save all working proxies into `live_proxies.txt`. This might take a few minutes depending on how many proxies it fetches.

### Step 2 — Configure the Main Script
Open `social_media_client.py` and fill in your own values at the top of the file:
```python
ENDPOINT = "https://your-endpoint-here.cloudfunctions.net/your-function"
UID = "YOUR_UID_HERE"
```
Also update the `Origin` and `Referer` fields in the `HEADERS` section to match your own website.

### Step 3 — Run the Main Script
Run `social_media_client.py`. It will automatically read from `live_proxies.txt` and fire requests through each working proxy concurrently. A summary will print at the end showing how many succeeded and how many failed.

> **Note:** Run the checker every time before running the main script to make sure your proxy list is fresh.

## What I learned
- How platforms fingerprint and detect automated traffic at the HTTP layer
- How proxy chaining and SOCKS5 routing works at a network level
- How the Tor network builds circuits and how to control them programmatically
- How to reverse engineer API calls using browser devtools to understand client-server communication

## Tools and Libraries
- Python, Requests, Stem, Tkinter, ThreadPoolExecutor

## Disclaimer
This project was built for educational purposes to understand network traffic analysis and anonymization. It was tested only on personal accounts and endpoints.
