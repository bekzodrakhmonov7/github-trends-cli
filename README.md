# GitHub Trends CLI

A command-line interface (CLI) application to fetch the most starred GitHub repositories based on a specified time duration and limit.

This project is part of the [roadmap.sh GitHub Trending CLI project](https://roadmap.sh/projects/github-trending-cli).

## What It Does

The GitHub Trends CLI queries the GitHub API to find public repositories created within a specified time period (day, week, month, or year) and sorts them by the number of stars in descending order. It returns a JSON object containing the repository name, owner, description, and star count for the top repositories up to the specified limit.

## Installation

1. Ensure you have Python 3 installed on your system.
2. Clone or download this repository.
3. No additional dependencies are required beyond the standard library (uses `requests` which is included in Python 3).

## Usage

Run the script from the command line:

```bash
python gh-trends-tracker.py [options]
```

### Options

- `-d, --duration`: Filter repositories by time period. Choices: `day`, `week`, `month`, `year`. Default: `week`.
- `-l, --limit`: Limit the number of repositories returned. Default: 10.

## Examples

### Example 1: Default usage (week, 10 repos)

**Command:**
```bash
python gh-trends-tracker.py
```

**Output:**
```json
{
  "microsoft/vscode": {
    "owner": "microsoft",
    "description": "Visual Studio Code",
    "stars": 150000
  },
  "facebook/react": {
    "owner": "facebook",
    "description": "A declarative, efficient, and flexible JavaScript library for building user interfaces.",
    "stars": 200000
  }
  // ... more repositories
}
```

### Example 2: Monthly trending with 5 repos

**Command:**
```bash
python gh-trends-tracker.py --duration month --limit 5
```

**Output:**
```json
{
  "tensorflow/tensorflow": {
    "owner": "tensorflow",
    "description": "An Open Source Machine Learning Framework for Everyone",
    "stars": 175000
  },
  "kubernetes/kubernetes": {
    "owner": "kubernetes",
    "description": "Production-Grade Container Scheduling and Management",
    "stars": 100000
  }
  // ... more repositories
}
```

### Example 3: Daily trending

**Command:**
```bash
python gh-trends-tracker.py -d day
```

**Output:**
```json
{
  "some/new-repo": {
    "owner": "someuser",
    "description": "A newly created popular repository",
    "stars": 5000
  }
  // ... more repositories
}
```

## Note

*Only the README was vibecoded. The actual CLI application code was implemented manually.*

## License

This project is open source. Please refer to the [roadmap.sh project page](https://roadmap.sh/projects/github-trending-cli) for more details.