# KillerPh — Kill the Phishers
![V2](https://img.shields.io/badge/v2.0-Coming%20Soon-blue)
![V3](https://img.shields.io/badge/v3.0-Planned-purple)
![Version](https://img.shields.io/badge/version-1.0.0-blue)
![Python](https://img.shields.io/badge/Python-3.10%2B-yellow)
![Tests](https://img.shields.io/badge/tests-34%20passed-brightgreen)
![Security](https://img.shields.io/badge/Security-Blue%20Team-blue)
![Mode](https://img.shields.io/badge/Mode-Offline-green)
![Python](https://img.shields.io/badge/Python-3.14-yellow)

## Overview

KillerPh is an offline, rule-based phishing email
risk analysis tool developed using Python.

It analyzes email headers, message content, URLs
and reported authentication results to identify
potential phishing indicators and generate
security recommendations.

Designed as a cybersecurity portfolio project
focused on SOC operations, email security and
defensive security.

## Features

- Raw email analysis
- EML file analysis
- Email header extraction
- Sender and Reply-To domain mismatch detection
- SPF, DKIM and DMARC header analysis
- Suspicious URL detection
- Phishing keyword and phrase detection
- Rule-based risk scoring (0-100)
- Security recommendations
- Interactive command-line interface
- Offline analysis
- 34 automated unit and integration tests

## Risk Classification

| Score | Risk Level |
|-------|------------|
| 0-19 | LOW |
| 20-39 | MODERATE |
| 40-69 | HIGH |
| 70-100 | CRITICAL |

## Technologies

- Python
- Regular Expressions
- Python Email Parser
- URL Parsing
- Python unittest
- Git and GitHub

## System Architecture

```mermaid
flowchart TD
    A[Raw Email / EML File] --> B[Email Parser]
    B --> C[Detection Engine]

    C --> D[Header Analyzer]
    C --> E[URL Analyzer]
    C --> F[Keyword Analyzer]

    D --> G[Risk Scoring Engine]
    E --> G
    F --> G

    G --> H[Security Report]
    H --> I[Security Recommendations]

    style A fill:#164e63,color:#fff
    style B fill:#1d4ed8,color:#fff
    style C fill:#334155,color:#fff
    style D fill:#334155,color:#fff
    style E fill:#334155,color:#fff
    style F fill:#334155,color:#fff
    style G fill:#854d0e,color:#fff
    style H fill:#166534,color:#fff
    style I fill:#166534,color:#fff
```

## Installation & Usage

### Requirements

- Python 3.14 (tested version)
- Windows 11 or Kali Linux
- Internet connection for downloading

No third-party Python packages are required.

### Windows — PowerShell

Download and extract KillerPh directly from GitHub:

```powershell
cd $env:USERPROFILE

Invoke-WebRequest -UseBasicParsing -Uri "https://github.com/Uinduwara/KillerPH/archive/refs/tags/v1.0.0.zip" -OutFile "KillerPh.zip"

Expand-Archive -Path "KillerPh.zip" -DestinationPath "KillerPh"

cd KillerPh\KillerPH-1.0.0

python -m killerph.cli
```

### Windows — Command Prompt (CMD)

After downloading and extracting KillerPh using
the PowerShell instructions above, open CMD:

```cmd
cd /d "%USERPROFILE%\KillerPh\KillerPH-1.0.0"
python -m killerph.cli
```

### Linux — Terminal

Clone the v1.0.0 release using Git:

```bash
git clone --branch v1.0.0 --depth 1 https://github.com/Uinduwara/KillerPH.git

cd KillerPH

python3 -m killerph.cli
```

### Available Options

```text
[1] Analyze raw email
[2] Analyze .eml file
[3] About KillerPh
[0] Exit
```

### Test with Sample Emails

Select option 2 and enter one of the following paths:

Phishing email:

```text
samples/phishing_sample.eml
```

Normal email:

```text
samples/normal_sample.eml
```

For raw email analysis, select option 1,
paste the email and type END on a separate line.

### Package Distribution

Direct installation through pip, pipx, APT and
WinGet is not currently available.

Future releases may introduce installable packages
and global CLI command support.

## Platform Compatibility

| Operating System | Python Version | Automated Tests |
|------------------|----------------|-----------------|
| Windows 11 | 3.14.3 | 34/34 Passed |
| Kali Linux | 3.14.10 | 34/34 Passed |

KillerPh has been tested on both Windows and
Kali Linux environments.

No third-party Python packages are required.

## Usage

Launch KillerPh:

```bash
python -m killerph.cli
```

Available options:

```text
[1] Analyze raw email
[2] Analyze .eml file
[3] About KillerPh
[0] Exit
```

For raw email analysis, paste the original email
and type END on a separate line.

For EML analysis, provide the path to a downloaded
.eml file.

## Automated Testing

Run the test suite:

```bash
python -m unittest discover -s tests -v
```

| Test Module | Passed |
|-------------|--------|
| Email Parser | 4 |
| URL Analyzer | 7 |
| Header Analyzer | 7 |
| Keyword Analyzer | 6 |
| Risk Scorer | 7 |
| Integration | 3 |
| Total | 34 |

## Screenshots

### 1. KillerPh Main Menu

![Main Menu](docs/screenshots/01-main-menu.png)

### 2. Raw Phishing Email Input

![Phishing Input](docs/screenshots/02-phishing-input.png)

### 3. Critical Risk Analysis

![Phishing Analysis](docs/screenshots/03-phishing-analysis.png)

### 4. Normal Email Input

![Normal Input](docs/screenshots/04-normal-input.png)

### 5. Low Risk Analysis

![Normal Email](docs/screenshots/05-normal-email.png)


### 6. EML Security Analysis

![EML Analysis](docs/screenshots/07-eml-analysis.png)

### 7. Automated Testing Results

![Automated Tests](docs/screenshots/08-automated-tests.png)

### 8. Kali Linux Automated Testing

![Kali Tests](docs/screenshots/09-kali-automated-tests.png)

### 9. Kali Linux Phishing Analysis

![Kali Analysis](docs/screenshots/10-kali-phishing-analysis.png)

## Security and Privacy

KillerPh performs its analysis offline without
sending email content to external services.

Suspicious URLs are analyzed without visiting them.

Private email samples should never be uploaded
to public repositories.

## Limitations

- Risk scores are not phishing probabilities.
- Low risk does not guarantee email safety.
- Authentication headers are not independently verified.
- No live URL reputation checking.
- No attachment malware scanning.
- Predefined keyword and detection rules.
- Other operating systems and Python versions
  have not been officially tested.

## Development Roadmap

KillerPh is an evolving cybersecurity project
focused on improving phishing detection and
supporting defensive security operations.

### KillerPh v1.0 — Rule-Based Detection

![Status](https://img.shields.io/badge/Status-Implemented-brightgreen)

- [x] Offline email analysis
- [x] Raw email and EML file support
- [x] Email header analysis
- [x] Suspicious URL detection
- [x] Phishing keyword detection
- [x] Rule-based risk scoring
- [x] Security recommendations
- [x] Interactive CLI
- [x] 34 automated tests passed

### KillerPh v2.0 — Intelligent Detection

![Status](https://img.shields.io/badge/Status-Coming%20Soon-blue)

- [ ] Machine Learning-based phishing classification
- [ ] Hybrid rule-based and ML detection
- [ ] NLP-based email content analysis
- [ ] TF-IDF feature extraction
- [ ] Configurable detection rules
- [ ] Offline model training and retraining
- [ ] Precision, recall and F1-score evaluation
- [ ] Improved phishing detection capabilities

### KillerPh v3.0 — Advanced Threat Intelligence

![Status](https://img.shields.io/badge/Status-Planned-purple)

- [ ] Optional threat intelligence integration
- [ ] URL and domain reputation checking
- [ ] Attachment hash analysis
- [ ] JSON and PDF security reports
- [ ] Batch email analysis
- [ ] Advanced detection rule updates
- [ ] SOC workflow integration

> Future features are planned and are subject
> to change based on research, development
> and security testing.

## License

KillerPh is released under the MIT License.

See the [LICENSE](LICENSE) file for details.