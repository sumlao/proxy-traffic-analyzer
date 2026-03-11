# proxy-traffic-analyzer
Python tool for studying proxy chaining, HTTP traffic analysis, Tor circuit rotation, and bot detection evasion techniques.
## What it does
- Fetches proxies from multiple public sources including GeoNode, ProxyScrape, and several GitHub repositories
- Validates proxies against HTTPS endpoints to filter dead or non-functional nodes
- Routes HTTP requests through proxy chains to analyze how platforms respond to traffic from different IP ranges
- Integrates Tor network support with automatic circuit renewal via stem, allowing programmatic IP rotation through the Tor anonymization network
- Implements browser fingerprint spoofing headers to study platform bot detection mechanisms

## What I learned
- How platforms fingerprint and detect automated traffic at the HTTP layer
- How proxy chaining and SOCKS5 routing works at a network level
- How the Tor network builds circuits and how to control them programmatically
- How to reverse engineer API calls using browser devtools to understand client-server communication

## Tools and Libraries
- Python, Requests, Selenium, undetected-chromedriver, Stem, Tkinter, ThreadPoolExecutor

## Disclaimer
This project was built for educational purposes to understand network traffic analysis and anonymization. It was tested only on personal accounts and endpoints.
