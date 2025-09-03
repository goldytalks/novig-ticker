# 🚀 NEW LAPTOP SETUP GUIDE
## Complete Setup for Novig Ticker on Fresh Machine

### Prerequisites Check
```bash
# Verify Python 3 is installed
python3 --version
# Should show Python 3.7 or higher

# If Python not installed:
# macOS: Install from python.org or use Homebrew: brew install python
# Windows: Download from python.org
# Linux: sudo apt install python3 (Ubuntu/Debian) or equivalent
```

### Step 1: Download the Project
```bash
# Clone the repository
git clone https://github.com/YOUR-USERNAME/novig-ticker.git

# Navigate to project
cd novig-ticker

# Verify all files are present
ls -la
# Should show: ticker-server.py, novig-ticker-controller.html, novig-ticker-obs-CONNECTED.html, README.md
```

### Step 2: Start the Server
```bash
# Start the ticker server
python3 ticker-server.py

# Look for this success message:
# [Server] Starting ticker server on http://localhost:8095
# [Server] Controller: http://localhost:8095/novig-ticker-controller.html
# [Server] OBS Display: http://localhost:8095/novig-ticker-obs-CONNECTED.html
# [Server] Ready to save ticker data automatically!
```

### Step 3: Test the Controller
1. Open web browser
2. Go to: `http://localhost:8095/novig-ticker-controller.html`
3. Click **"Refresh Odds Now"**
4. Verify status shows: **"Connected + Saving to File"**
5. Check that real Novig odds appear (not "Loading..." or sample data)

### Step 4: Setup OBS Studio
1. Open OBS Studio
2. Click **"+"** to add source
3. Select **"Browser"**
4. Name it: **"Novig Ticker"**
5. Settings:
   - **URL:** `http://localhost:8095/novig-ticker-obs-CONNECTED.html`
   - **Width:** `1920`
   - **Height:** `73`
   - **FPS:** `30`
6. Click **"OK"**

### Step 5: Verify Auto-Sync
1. In controller, change ticker speed → OBS should update immediately
2. Change sport selection → OBS should mirror instantly
3. Toggle team names → OBS should follow
4. **SUCCESS:** OBS ticker matches controller preview exactly!

## 🔧 Troubleshooting New Setup

### Python Not Found
```bash
# Try these alternatives:
python --version
py --version
python3 --version

# Install if missing:
# macOS: brew install python3
# Windows: Download from python.org
# Linux: sudo apt install python3
```

### Port 8095 Already in Use
```bash
# Check what's using the port
lsof -i :8095

# Kill any conflicting process
pkill -f ticker-server.py

# Or use different port (edit ticker-server.py)
```

### Browser Security Warnings
- Use `http://localhost:8095` (not file:// URLs)
- Allow local connections in browser if prompted
- Disable ad blockers for localhost

### OBS Browser Source Issues
- Ensure OBS is updated to latest version
- Try refreshing the Browser Source (right-click → Restart)
- Check that URLs are typed exactly as shown

## 🎯 Success Checklist

- [ ] Python 3.7+ installed and working
- [ ] Project files downloaded to local folder
- [ ] Server starts without errors
- [ ] Controller loads and shows "Connected + Saving to File"
- [ ] Real Novig odds display in controller
- [ ] OBS Browser Source added with correct URL
- [ ] Ticker appears in OBS and scrolls
- [ ] Changes in controller sync to OBS automatically

## 🏆 Daily Workflow (After Setup)

### Starting Stream:
```bash
cd novig-ticker
python3 ticker-server.py
# Open http://localhost:8095/novig-ticker-controller.html
# Click "Refresh Odds Now"
```

### During Stream:
- Use controller to adjust speed, sports, team names
- Everything syncs to OBS automatically
- Click "Refresh Odds Now" for latest data

### Ending Stream:
- Close terminal (server stops automatically)
- Or if running in background: `pkill -f ticker-server.py`

## ⚡ Pro Tips for New Setup

1. **Bookmark controller URL** for quick access
2. **Test sync before going live** - change a setting to verify
3. **Keep project folder organized** - don't move files around
4. **Use background mode for daily use:** `nohup python3 ticker-server.py &`
5. **Check firewall settings** if having connection issues

---

**🎉 You're all set! Professional sports ticker running on your new laptop with automatic Novig odds and OBS sync!**