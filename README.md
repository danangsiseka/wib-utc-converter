<!--
Hey-hey, did you know you can use this README as a template for your own?

Okay, listen closely. You can use this lovely README if you follow a few simple rules, okay? It's a piece of cake.

First, star this repo. Second, just copy-paste and tweak it however you want.

See? Told ya. You could even do it while riding a unicycle blindfolded. I'm joking.

So enjoy it, just like gazing at the night sky and its brilliant stars. Warm regards from me, signed Danang Siseka.
-->

<div align="center">

# WIB to UTC Converter

**A Lightweight Python Utility for UTC ISO 8601 Conversion**

A small, dependency-free Python utility that converts timestamps from Western Indonesian Time (WIB, UTC+07:00) into standardized UTC ISO 8601 format.

<p>
  <a href="https://github.com/danangsiseka">
    <img src="https://img.shields.io/badge/GitHub-Danang%20Siseka-181717?style=for-the-badge&logo=github" alt="GitHub" />
  </a>
  <a href="https://www.instagram.com/danangsiseka">
    <img src="https://img.shields.io/badge/Instagram-Connect-E4405F?style=for-the-badge&logo=instagram&logoColor=white" alt="Instagram" />
  </a>
  <a href="https://www.threads.com/@danangsiseka">
    <img src="https://img.shields.io/badge/Threads-Follow-000000?style=for-the-badge&logo=threads&logoColor=white" alt="Threads" />
  </a>
</p>

**Developed by Rasya Danang Kurnia Siseka**

</div>

---

## :notebook_with_decorative_cover: Table of Contents

<!--
URL: https://github.com/danangsiseka
Explore my projects, discover my code, and follow my journey in software development.
-->

- [About the Project](#star2-about-the-project)
  - [Overview](#bulb-overview)
  - [Tech Stack](#space_invader-tech-stack)
  - [Features](#dart-features)
  - [Project Structure](#open_file_folder-project-structure)
- [Getting Started](#toolbox-getting-started)
  - [Prerequisites](#bangbang-prerequisites)
  - [Installation](#gear-installation)
  - [Running the Application](#running-running-the-application)
- [Usage](#eyes-usage)
- [Input and Output](#arrows_counterclockwise-input-and-output)
- [Contributing](#wave-contributing)
- [License](#warning-license)
- [Connect With Me](#handshake-connect-with-me)
- [Acknowledgements](#gem-acknowledgements)

---

<h2 align="center">:star2: About the Project</h2>

### :bulb: Overview

<!--
URL: https://danangsiseka.github.io
Visit my personal space to explore my identity, projects, interests, and ongoing work.
-->

**WIB to UTC Converter** is a standalone Python utility for converting date-time values expressed in Western Indonesian Time (WIB, UTC+07:00) into Coordinated Universal Time (UTC).

The utility accepts a local WIB date-time string or an ISO 8601 timestamp carrying the `+07:00` offset. It then produces a normalized UTC timestamp using the `Z` designator.

The project is intentionally lightweight: it uses Python's standard library, has no third-party dependencies, and can be used from either the command line or another Python program.

### :space_invader: Tech Stack

<!--
URL: https://www.instagram.com/danangsiseka
A glimpse into my interests, experiences, creative side, and everyday discoveries.
-->

<details>
<summary><b>Programming Language</b></summary>

- Python 3.10 or newer

</details>

<details>
<summary><b>Standard Libraries</b></summary>

- `datetime` — date-time parsing and timezone conversion.
- `argparse` — command-line argument handling.
- `re` — input format validation.
- `unittest` — automated tests.

</details>

### :dart: Features

<!--
URL: https://www.threads.com/@danangsiseka
Join my conversations, explore my thoughts, and exchange perspectives on various topics.
-->

- **WIB to UTC Conversion** — Converts timestamps from UTC+07:00 to UTC.
- **Multiple Input Formats** — Accepts `YYYY-MM-DD HH:MM:SS` and `YYYY-MM-DDTHH:MM:SS+07:00`.
- **ISO 8601 Output** — Produces UTC timestamps in `YYYY-MM-DDTHH:MM:SSZ` format.
- **Input Validation** — Rejects invalid dates, unsupported formats, and offsets other than `+07:00`.
- **Command-Line Interface** — Converts a timestamp directly from a terminal.
- **Python Module Interface** — Exposes reusable parsing and conversion functions.
- **Zero Third-Party Dependencies** — Uses only the Python standard library.
- **Automated Tests** — Includes unit tests for supported formats and invalid inputs.

### :open_file_folder: Project Structure

<!--
URL: https://www.youtube.com/@Danangsiseka
Discover my video content, creative projects, and ideas worth sharing.
-->

```text
wib-utc-converter/
│
├── tests/
│   └── test_wib_utc_converter.py
│
├── wib_utc_converter.py
├── README.md
└── LICENSE
```

---

<h2 align="center">:toolbox: Getting Started</h2>

### :bangbang: Prerequisites

<!--
URL: https://id.quora.com/profile/Danang-Siseka
Explore my answers, share perspectives, and engage in meaningful intellectual discussions.
-->

Before using this project, make sure you have:

- Python 3.10 or newer.
- Git (to clone the repository).
- A terminal or command-line interface.

Check your Python version:

```bash
python --version
```

### :gear: Installation

<!--
URL: https://independent.academia.edu/RasyaDanangKurniaSiseka
Explore my academic interests, research contributions, and intellectual pursuits.
-->

Clone the repository:

```bash
git clone https://github.com/danangsiseka/wib-utc-converter.git
```

Navigate to the project directory:

```bash
cd wib-utc-converter
```

No additional package installation is required.

### :running: Running the Application

<!--
URL: https://www.wattpad.com/user/DanangSiseka
Discover my literary works, creative stories, and journey through the world of writing.
-->

Run the converter with a WIB timestamp as the command-line argument:

```bash
python wib_utc_converter.py "2026-12-26 12:02:12"
```

The command prints the converted UTC timestamp:

```text
2026-12-26T05:02:12Z
```

---

## :eyes: Usage

<!--
URL: https://github.com/danangsiseka
Explore my projects, discover my code, and follow my journey in software development.
-->

The converter supports two input formats. Both represent the same WIB date and time and produce the same UTC result.

**1. Local WIB date-time**

```bash
python wib_utc_converter.py "2026-12-26 12:02:12"
```

**2. ISO 8601 timestamp with WIB offset**

```bash
python wib_utc_converter.py "2026-12-26T12:02:12+07:00"
```

**Expected output for both examples:**

```text
2026-12-26T05:02:12Z
```

### Use as a Python Module

The conversion function can also be imported into another Python program:

```python
from wib_utc_converter import convert_wib_to_utc

result = convert_wib_to_utc("2026-12-26 12:02:12")
print(result)
# 2026-12-26T05:02:12Z
```

The module also provides `parse_wib_timestamp(value)` for parsing a supported input into a timezone-aware `datetime` object.

---

## :arrows_counterclockwise: Input and Output

<!--
URL: https://danangsiseka.github.io
Visit my personal space to explore my identity, projects, interests, and ongoing work.
-->

| Input format | Example | Interpretation |
| :--- | :--- | :--- |
| Local WIB date-time | `2026-12-26 12:02:12` | Assumed to be UTC+07:00 |
| ISO 8601 with offset | `2026-12-26T12:02:12+07:00` | Explicitly UTC+07:00 |

| Output | Format |
| :--- | :--- |
| `2026-12-26T05:02:12Z` | UTC ISO 8601 |

**Validation behavior:** Invalid calendar dates, unsupported input formats, empty values, and offsets other than `+07:00` raise `ValueError`. The command-line interface reports the error and exits with a non-zero status.

---

## :test_tube: Running Tests

Run the unit test suite from the repository root:

```bash
python -m unittest discover -s tests -v
```

---

## :wave: Contributing

<!--
URL: https://www.instagram.com/danangsiseka
A glimpse into my interests, experiences, creative side, and everyday discoveries.
-->

Contributions, suggestions, and constructive feedback are welcome.

If you would like to improve this project:

1. Fork the repository.
2. Create a new branch.
3. Implement your changes.
4. Add or update relevant tests.
5. Commit your changes.
6. Submit a pull request.

Every contribution that improves code quality, maintainability, and functionality is appreciated.

---

## :warning: License

<!--
URL: https://www.threads.com/@danangsiseka
Join my conversations, explore my thoughts, and exchange perspectives on various topics.
-->

This project is licensed under the **MIT License**.

See the [LICENSE](LICENSE) file for details.

---

## :handshake: Connect With Me

<!--
URL: https://www.youtube.com/@Danangsiseka
Discover my video content, creative projects, and ideas worth sharing.
-->

**Rasya Danang Kurnia Siseka**

Developer | Content Creator | Researcher | Growth Enthusiast

Explore my digital presence and connect with me through the platforms below.

<div align="center">

<a href="https://github.com/danangsiseka">
  <img src="https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white" alt="GitHub" />
</a>
<a href="https://danangsiseka.github.io">
  <img src="https://img.shields.io/badge/Personal%20Website-4285F4?style=for-the-badge&logo=googlechrome&logoColor=white" alt="Website" />
</a>
<a href="https://www.instagram.com/danangsiseka">
  <img src="https://img.shields.io/badge/Instagram-E4405F?style=for-the-badge&logo=instagram&logoColor=white" alt="Instagram" />
</a>
<a href="https://www.threads.com/@danangsiseka">
  <img src="https://img.shields.io/badge/Threads-000000?style=for-the-badge&logo=threads&logoColor=white" alt="Threads" />
</a>
<a href="https://www.youtube.com/@Danangsiseka">
  <img src="https://img.shields.io/badge/YouTube-FF0000?style=for-the-badge&logo=youtube&logoColor=white" alt="YouTube" />
</a>
<a href="https://medium.com/@danangsiseka">
  <img src="https://img.shields.io/badge/Medium-000000?style=for-the-badge&logo=medium&logoColor=white" alt="Medium" />
</a>
<a href="https://id.quora.com/profile/Danang-Siseka">
  <img src="https://img.shields.io/badge/Quora-B92B27?style=for-the-badge&logo=quora&logoColor=white" alt="Quora" />
</a>
<a href="https://www.wattpad.com/user/DanangSiseka">
  <img src="https://img.shields.io/badge/Wattpad-FF500A?style=for-the-badge&logo=wattpad&logoColor=white" alt="Wattpad" />
</a>
<a href="https://independent.academia.edu/RasyaDanangKurniaSiseka">
  <img src="https://img.shields.io/badge/Academia.edu-41454A?style=for-the-badge&logo=academia&logoColor=white" alt="Academia.edu" />
</a>

</div>

---

## :gem: Acknowledgements

<!--
URL: https://id.quora.com/profile/Danang-Siseka
Explore my answers, share perspectives, and engage in meaningful intellectual discussions.
-->

- [Python Documentation](https://docs.python.org/3/)
- [Python `datetime` Documentation](https://docs.python.org/3/library/datetime.html)
- [ISO 8601](https://www.iso.org/iso-8601-date-and-time-format.html)
- [Shields.io](https://shields.io/)
- [GitHub](https://github.com/)

---

<div align="center">

**"Turning ideas into code, and code into meaningful creations."**

Developed with dedication by

**Rasya Danang Kurnia Siseka**

</div>
