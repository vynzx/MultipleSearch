<div align="center">

<pre>
███╗   ███╗██╗   ██╗██╗  ████████╗██╗██████╗ ██╗     ███████╗███████╗███████╗ █████╗ ██████╗  ██████╗██╗  ██╗
████╗ ████║██║   ██║██║  ╚══██╔══╝██║██╔══██╗██║     ██╔════╝██╔════╝██╔════╝██╔══██╗██╔══██╗██╔════╝██║  ██║
██╔████╔██║██║   ██║██║     ██║   ██║██████╔╝██║     █████╗  ███████╗█████╗  ███████║██████╔╝██║     ███████║
██║╚██╔╝██║██║   ██║██║     ██║   ██║██╔═══╝ ██║     ██╔══╝  ╚════██║██╔══╝  ██╔══██║██╔══██╗██║     ██╔══██║
██║ ╚═╝ ██║╚██████╔╝███████╗██║   ██║██║     ███████╗███████╗███████║███████╗██║  ██║██║  ██║╚██████╗██║  ██║
╚═╝     ╚═╝ ╚═════╝ ╚══════╝╚═╝   ╚═╝╚═╝     ╚══════╝╚══════╝╚══════╝╚══════╝╚═╝  ╚═╝╚═╝  ╚═╝ ╚═════╝╚═╝  ╚═╝
                                                                                                             
</pre>

# MultipleSearch

**Multi-Search Engine Launcher made in Python**

</div>

---

MultipleSearch is a lightweight desktop application written in Python that allows users to search across multiple search engines simultaneously.

Instead of manually opening each search engine, MultipleSearch lets you select your preferred search engines and launch all selected searches with a single click.

Designed to work on **Windows, Linux and macOS**, subject to platform-specific styling compatibility.

---

## Features

### Search Engines

MultipleSearch supports the following search engines:

- Brave Search
- Google
- DuckDuckGo
- Yandex
- Yahoo
- Ibou
- Bing
- Lilo
- Qwant
- Qwant Junior
- Ecosia

### Search Management

- Search across multiple search engines simultaneously.
- Select individual search engines using checkboxes.
- Open search results in separate browser tabs.
- Automatically URL-encode search queries.
- Use your default web browser to display results.

### Interface

- Simple graphical user interface.
- Built with CustomTkinter.
- Dark interface.
- Custom window styling on supported platforms.

---

## Preview

```text
╔══════════════════════════════════════════════════════════════════════════════╗
║                                                                              ║
║                              MultipleSearch                                  ║
║                                                                              ║
║                    ┌──────────────────────────────────┐                      ║
║                    │ What do you want to search ?     │                      ║
║                    └──────────────────────────────────┘                      ║
║                                                                              ║
║                              [ ] Brave                                       ║
║                              [ ] Google                                      ║
║                              [ ] DuckDuckGo                                  ║
║                              [ ] Yandex                                      ║
║                              [ ] Yahoo                                       ║
║                              [ ] Ibou                                        ║
║                              [ ] Bing                                        ║
║                              [ ] Lilo                                        ║
║                              [ ] Qwant                                       ║
║                              [ ] Qwant Junior                                ║
║                              [ ] Ecosia                                      ║
║                                                                              ║
║                         ┌────────────────────┐                               ║
║                         │       Search       │                               ║
║                         └────────────────────┘                               ║
║                                                                              ║
╚══════════════════════════════════════════════════════════════════════════════╝
```

---

## Requirements

- Python 3.10 or newer.
- Internet connection.
- A web browser.
- Tk support for your Python installation.

Supported operating systems:

- Windows
- Linux
- macOS

---

## Installation

### 1. Install Python

Download Python from the official website:

https://www.python.org/downloads/

Make sure Python is available from your terminal.

### 2. Clone the repository

```bash
git clone https://github.com/vynzx/MultipleSearch.git
cd MultipleSearch
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

On systems where Python is invoked using `python3`:

```bash
python3 -m pip install -r requirements.txt
```

### 4. Launch MultipleSearch

**Windows:**

```bash
py multiplesearch.pyw
```

**Linux / MacOS:**

```bash
python3 multiplesearch.pyw
```

> [!NOTE]
> If you use Windows, you can download an executable file at https://github.com/vynzx/MultipleSearch/releases.
---

## Dependencies

MultipleSearch uses the following Python libraries:

| Library | Purpose |
|---|---|
| [CustomTkinter](https://pypi.org/project/customtkinter/) | Modern graphical user interface |
| [pywinstyles](https://pypi.org/project/pywinstyles/) | Windows window styling |

---

Made with Python 🐍