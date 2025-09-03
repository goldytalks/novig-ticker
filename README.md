# Novig Sports Ticker for OBS Studio

A complete, automated sports ticker system that fetches real Novig odds and displays them in OBS Studio with automatic synchronization.

## Features

- **Real-time Novig odds** fetching and display
- **Automatic sync** between controller and OBS display
- **Professional animated ticker** with scrolling text
- **Easy OBS integration** via Browser Source
- **Live controls** for speed, sport selection, and team names
- **Zero manual file management** - everything syncs automatically

## System Requirements

- Python 3.7 or higher
- Modern web browser (Chrome, Firefox, Safari, Edge)
- OBS Studio with Browser Source support
- Internet connection for fetching odds

## Quick Setup (30 seconds)

### 1. Download & Setup
```bash
git clone https://github.com/YOUR-USERNAME/novig-ticker.git
cd novig-ticker
python3 ticker-server.py
```

### 2. Open Controller
Go to: `http://localhost:8095/novig-ticker-controller.html`
Click **"Refresh Odds Now"**

### 3. Add to OBS
1. Add **Browser Source** in OBS
2. URL: `http://localhost:8095/novig-ticker-obs-CONNECTED.html`
3. Size: Width `1920`, Height `73`
4. FPS: `30`

**Done!** Your ticker will automatically sync between controller and OBS.

## Files Included

- `ticker-server.py` - HTTP server that handles file serving and data saving
- `novig-ticker-controller.html` - Web interface for managing the ticker
- `novig-ticker-obs-CONNECTED.html` - OBS display that auto-syncs with controller
- `ticker-data.json` - Auto-generated sync file (created on first run)

## Usage

### Starting the System
```bash
# Method 1: Keep terminal open (recommended for testing)
python3 ticker-server.py

# Method 2: Run in background
nohup python3 ticker-server.py &
```

### Controller Features
- **Refresh Odds Now** - Fetch latest Novig odds
- **Speed Control** - Adjust ticker scrolling speed
- **Sport Selection** - Choose which sports to display
- **Team Names Toggle** - Show/hide team names
- **Status Display** - Shows connection and file saving status

### OBS Integration
Once added as a Browser Source, the ticker will:
- Automatically display current odds from your controller
- Update in real-time when you change settings
- Maintain professional appearance with smooth scrolling
- Work across multiple OBS scenes

## Troubleshooting

### Server Won't Start
```bash
# Kill any existing server and restart
pkill -f ticker-server.py
sleep 2
python3 ticker-server.py
```

### Controller Shows No Odds
1. Check internet connection
2. Click "Refresh Odds Now" again
3. Check browser console (F12) for errors

### OBS Not Updating
1. Verify server is running: `ps aux | grep ticker-server`
2. Check OBS Browser Source URL is exactly: `http://localhost:8095/novig-ticker-obs-CONNECTED.html`
3. Right-click Browser Source in OBS → Restart

### Background Server Management
```bash
# Check if running
ps aux | grep ticker-server

# Stop background server
pkill -f ticker-server.py

# View background logs
tail -f nohup.out
```

## Advanced Configuration

### Custom Port
If port 8095 is in use:
1. Edit `ticker-server.py`, find the `run_server()` call
2. Change to `run_server(8096)` (or any free port)
3. Update URLs in controller and OBS to use new port

### Multiple Scenes
Add the same Browser Source URL to multiple OBS scenes - they'll all sync automatically.

## Architecture

This system uses a simple but effective architecture:
1. **Python HTTP Server** serves files and handles data persistence
2. **Controller Interface** fetches odds and saves to JSON file
3. **OBS Display** reads from JSON file for real-time updates
4. **File-based sync** ensures perfect synchronization

## Support

For issues or questions:
1. Check the troubleshooting section above
2. Verify all files are present and server is running
3. Test with a fresh browser session

## License

Open source - use freely for streaming and content creation.