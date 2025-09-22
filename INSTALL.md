# Installation Guide

This guide helps you install the prerequisites for the MiniLM MLOps Demo on different platforms.

## Windows

### Option 1: Docker Desktop (Recommended)

1. **Install Docker Desktop:**
   - Download from: https://www.docker.com/products/docker-desktop/
   - Enable WSL2 integration during installation
   - Restart your computer after installation

2. **Install Make (Optional, for convenience):**
   ```powershell
   # Using Chocolatey (if you have it)
   choco install make
   
   # Or download from: https://www.gnu.org/software/make/
   ```

3. **Verify installation:**
   ```powershell
   docker --version
   docker-compose --version
   make --version  # Optional
   ```

### Option 2: WSL2 + Docker

1. **Enable WSL2:**
   ```powershell
   # Run as Administrator
   wsl --install
   ```

2. **Install Docker in WSL2:**
   ```bash
   # In WSL2 terminal
   sudo apt update
   sudo apt install docker.io docker-compose make
   sudo usermod -aG docker $USER
   ```

3. **Start Docker service:**
   ```bash
   sudo service docker start
   ```

### Option 3: Local Python

1. **Install Python 3.11:**
   - Download from: https://www.python.org/downloads/
   - Check "Add Python to PATH" during installation

2. **Install Git:**
   - Download from: https://git-scm.com/download/win

3. **Verify installation:**
   ```cmd
   python --version
   pip --version
   git --version
   ```

## macOS

### Using Homebrew (Recommended)

```bash
# Install Homebrew if you don't have it
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# Install prerequisites
brew install docker docker-compose make python@3.11 git

# Start Docker Desktop
open /Applications/Docker.app
```

### Manual Installation

1. **Docker Desktop:** Download from https://www.docker.com/products/docker-desktop/
2. **Python:** Download from https://www.python.org/downloads/
3. **Git:** Download from https://git-scm.com/download/mac
4. **Make:** Usually pre-installed on macOS

## Linux (Ubuntu/Debian)

```bash
# Update package list
sudo apt update

# Install prerequisites
sudo apt install docker.io docker-compose make python3 python3-pip python3-venv git

# Add user to docker group
sudo usermod -aG docker $USER

# Start Docker service
sudo systemctl start docker
sudo systemctl enable docker

# Log out and back in for group changes to take effect
```

## Linux (CentOS/RHEL/Fedora)

```bash
# Install prerequisites
sudo dnf install docker docker-compose make python3 python3-pip git

# Start Docker service
sudo systemctl start docker
sudo systemctl enable docker

# Add user to docker group
sudo usermod -aG docker $USER
```

## Verification

After installation, verify everything works:

```bash
# Check Docker
docker --version
docker-compose --version

# Check Python (if using local Python)
python3 --version
pip --version

# Check Make (optional)
make --version

# Test Docker
docker run hello-world
```

## Next Steps

Once you have the prerequisites installed, you can run the demo:

```bash
# Clone the repository
git clone <repository-url>
cd mlops_minilm_demo

# Run the demo
make run
```

If you don't have `make`, use the Docker commands directly:

```bash
docker-compose up --build
```
