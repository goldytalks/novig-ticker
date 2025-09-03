# 🤖 CLAUDE CODE SETUP PROMPT
## For New Laptop Novig Ticker Installation

Copy and paste this prompt into Claude Code on your new laptop:

---

**CLAUDE CODE PROMPT:**

I want to set up the Novig Sports Ticker system on this new laptop. This is a complete OBS Studio ticker system that fetches real Novig odds and displays them with automatic synchronization.

I have the GitHub repository at: https://github.com/YOUR-USERNAME/novig-ticker

Please help me:

1. **Clone the repository** to a good location on this laptop
2. **Verify Python 3** is installed and working (install if needed)
3. **Start the ticker server** (`python3 ticker-server.py`)
4. **Test the controller** at `http://localhost:8095/novig-ticker-controller.html`
5. **Verify odds are loading** by clicking "Refresh Odds Now"
6. **Guide me through OBS setup** for the Browser Source
7. **Test the auto-sync** between controller and OBS

The system should show:
- Controller status: "Connected + Saving to File" 
- Real Novig odds displaying (not sample data)
- OBS ticker that updates when I change controller settings

Files needed:
- `ticker-server.py` - The HTTP server
- `novig-ticker-controller.html` - Controller interface  
- `novig-ticker-obs-CONNECTED.html` - OBS display
- `ticker-data.json` - Auto-created sync file

OBS Browser Source settings:
- URL: `http://localhost:8095/novig-ticker-obs-CONNECTED.html`
- Width: 1920, Height: 73, FPS: 30

Please walk me through each step and troubleshoot any issues that come up. I want to get this professional sports ticker running for streaming!

---

**USAGE INSTRUCTIONS:**

1. Open Claude Code on your new laptop
2. Copy the prompt above 
3. Paste it into Claude Code
4. Claude will guide you through the complete setup process
5. Follow the step-by-step instructions Claude provides
6. Test that everything works before your first stream

**WHAT CLAUDE WILL DO:**

- Check your Python installation
- Clone the GitHub repository  
- Start the server and verify it's running
- Help you test the controller interface
- Guide you through OBS Browser Source setup
- Verify the automatic sync is working
- Troubleshoot any issues that arise
- Provide ongoing support for daily usage

**EXPECTED RESULT:**

A fully working professional sports ticker in OBS that:
- Fetches real Novig odds automatically
- Updates in real-time as you change settings
- Syncs perfectly between controller and OBS display
- Works reliably for streaming

---

**💡 TIP:** Keep this prompt handy for setting up the ticker on additional laptops or helping others get started!