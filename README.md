<!--
Hey-hey, did you know you can use this README as a template for your own?

Okay, listen closely. You can use this lovely README if you follow a few simple rules, okay? It's a piece of cake.

First, star this repo. Second, just copy-paste and tweak it however you want.

See? Told ya. You could even do it while riding a unicycle blindfolded. I'm joking.

So enjoy it, just like gazing at the night sky and its brilliant stars. Warm regards from me, signed Danang Siseka.
-->

<div align="center">

# Rock-Paper-Scissors CLI

**A Lightweight Python Command-Line Rock-Paper-Scissors Game**

A small, dependency-free Python game where a player competes against a computer opponent that randomly selects rock, paper, or scissors. The application validates player input, reports each round's result, and tracks session scores.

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
- [Running Tests](#test_tube-running-tests)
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

**Rock-Paper-Scissors CLI** is a standalone Python command-line game that lets a player compete against a computer opponent in the classic rock-paper-scissors game.

The player enters `rock`, `paper`, or `scissors`. The computer selects one of the same choices at random, and the application evaluates the round using the standard game rules. Wins, losses, and draws are accumulated for the current session.

The project is intentionally lightweight: it uses Python's standard library, requires no third-party dependencies, and can be launched directly from a terminal.

### :space_invader: Tech Stack

<!--
URL: https://www.instagram.com/danangsiseka
A glimpse into my interests, experiences, creative side, and everyday discoveries.
-->

<details>
<summary><b>Programming Language</b></summary>

- Python 3.9 or newer

</details>

<details>
<summary><b>Standard Libraries</b></summary>

- `random` — selects the computer's move.
- `collections.abc` — provides the callable type used by the game interface.
- `typing` — provides optional type annotations.
- `unittest` — runs the automated test suite.
- `unittest.mock` — provides mock objects for session tests.

</details>

### :dart: Features

<!--
URL: https://www.threads.com/@danangsiseka
Join my conversations, explore my thoughts, and exchange perspectives on various topics.
-->

- **Three Standard Choices** — Supports `rock`, `paper`, and `scissors`.
- **Random Computer Opponent** — Selects the computer's move using Python's random choice function.
- **Case-Insensitive Input** — Trims surrounding whitespace and normalizes player input.
- **Round Outcome Evaluation** — Determines wins, losses, and draws according to the standard rules.
- **Session Score Tracking** — Maintains cumulative wins, losses, and draws while the application is running.
- **Replay Support** — Allows the player to start another round or finish the session.
- **Input Validation** — Rejects unsupported moves and invalid replay responses.
- **Graceful Exit** — Supports `q`, `quit`, and `exit`, as well as EOF and keyboard interruption.
- **Automated Tests** — Includes unit tests for input validation, game rules, score tracking, and exit behavior.
- **Zero Third-Party Dependencies** — Uses only the Python standard library.

### :open_file_folder: Project Structure

<!--
URL: https://www.youtube.com/@Danangsiseka
Discover my video content, creative projects, and ideas worth sharing.
-->

```text
rock-paper-scissors-cli/
│
├── src/
│   └── rps_game.py
│
├── tests/
│   └── test_rps_game.py
│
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

- Python 3.9 or newer.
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
git clone https://github.com/danangsiseka/rock-paper-scissors-cli.git
```

Navigate to the project directory:

```bash
cd rock-paper-scissors-cli
```

No additional package installation is required.

### :running: Running the Application

<!--
URL: https://www.wattpad.com/user/DanangSiseka
Discover my literary works, creative stories, and journey through the world of writing.
-->

Run the game from the repository root:

```bash
python src/rps_game.py
```

The application displays the game title and prompts the player to enter a move:

```text
Rock-Paper-Scissors
Choose rock, paper, or scissors. Enter 'q' to quit.
Your choice:
```

---

## :eyes: Usage

<!--
URL: https://github.com/danangsiseka
Explore my projects, discover my code, and follow my journey in software development.
-->

Enter one of the supported moves when prompted. The computer then selects its move, the application displays the result, and the session score is updated.

**Example round:**

```text
Rock-Paper-Scissors
Choose rock, paper, or scissors. Enter 'q' to quit.
Your choice: rock
You chose: rock
Computer chose: scissors
Result: WIN
Score — Wins: 1 | Losses: 0 | Draws: 0
Play another round? (y/n): n
Goodbye.
```

The computer's move is random, so the displayed result can differ between runs.

To continue playing, enter `y` or `yes` when asked whether to play another round. Enter `n` or `no` to finish the session. Enter `q`, `quit`, or `exit` at the move prompt to leave immediately.

---

## :arrows_counterclockwise: Input and Output

<!--
URL: https://danangsiseka.github.io
Visit my personal space to explore my identity, projects, interests, and ongoing work.
-->

| Input | Accepted values | Behavior |
| :--- | :--- | :--- |
| Player move | `rock`, `paper`, `scissors` | Starts a round after normalization. |
| Quit command | `q`, `quit`, `exit` | Ends the session. |
| Replay response | `y`, `yes` | Starts another round. |
| Replay response | `n`, `no` | Ends the session after the current round. |

| Player move | Computer move | Result |
| :--- | :--- | :--- |
| `rock` | `scissors` | Win |
| `rock` | `paper` | Loss |
| `paper` | `rock` | Win |
| `paper` | `scissors` | Loss |
| `scissors` | `paper` | Win |
| `scissors` | `rock` | Loss |
| Same move | Same move | Draw |

Invalid player moves and replay responses are rejected with a prompt to enter a supported value. Session scores are stored in memory and reset when the application exits.

---

## :test_tube: Running Tests

Run the unit test suite from the repository root:

```bash
python -m unittest discover -s tests -v
```

The tests cover choice normalization, invalid choices, all three round outcomes, score accumulation across rounds, invalid input handling, and clean exit behavior.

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
- [Python `random` Documentation](https://docs.python.org/3/library/random.html)
- [Python `unittest` Documentation](https://docs.python.org/3/library/unittest.html)
- [Shields.io](https://shields.io/)
- [GitHub](https://github.com/)

---

<div align="center">

**"Built by logic. Felt by humans."**

<br />

Developed with dedication by

**Rasya Danang Kurnia Siseka**

<br />

<a href="https://github.com/danangsiseka">
  <img src="https://img.shields.io/badge/Explore%20My%20GitHub-181717?style=for-the-badge&logo=github&logoColor=white" alt="Explore GitHub" />
</a>

</div>
