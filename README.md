# System Monitor

A desktop application for monitoring system resource usage.

![System Monitor Preview](assets/preview.png)

## Features

- Real-time CPU, RAM, and disk space usage (updated every second)
- Dynamic progress bars that change color based on load thresholds
- Custom UI styling via QSS

## Requirements

- Python 3.10+
- Windows 10/11

## Installation & Usage

```bash
git clone https://github.com/mun4ik0/SystemMonitor.git
cd SystemMonitor
pip install -r requirements.txt
python main.pyw
```

## Project Structure

```text
SystemMonitor/
├── main.pyw
├── ui/
│   └── gui.py
├── utils/
│   └── style_loader.py
├── styles/
│   └── style.qss
├── requirements.txt
└── README.md
```