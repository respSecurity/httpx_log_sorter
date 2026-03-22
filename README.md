# HTTPX Log Filter 🚀

A Python utility for quickly filtering [httpx] results. Allows you to instantly extract domains with a specific status code (e.g., only 200 OK) from a general list.

## 📋 Description
When httpx returns results with more than 1,000 lines, manually finding the ones you need is inconvenient. This script automates the process: you specify the source file and the required code, and the script creates a separate list.

## 💻 How to use

Run the script from the terminal, passing the path to the file and the status code you are interested in:

```bash
python3 httpx_logs_analysis.py <file name> <status code>
