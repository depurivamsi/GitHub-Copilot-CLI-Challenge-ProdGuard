# 🚨 ProdGuard

**Ask before you break production.**

ProdGuard is an open-source CLI tool that analyzes shell commands, SQL queries,
and infrastructure changes *before* you run them in production.

It uses **GitHub Copilot CLI** as a reasoning partner to explain risks,
estimate impact, and suggest safer alternatives.

---

## ✨ Why ProdGuard?

Production failures often happen because of:
- Dangerous shell commands (`rm -rf`, `chmod 777`)
- Unsafe SQL queries (`DELETE FROM table;`)
- Risky infra changes without safeguards

ProdGuard acts as your **last line of defense** before production.

---

## 🧠 How It Works

1. You pass a command or query (wrapped in quotes)
2. ProdGuard sends it to **GitHub Copilot CLI**
3. Copilot analyzes the production risk
4. You get:
   - Risk level (LOW → CRITICAL)
   - Explanation
   - Potential impact
   - Safer alternatives

---

## 📦 Installation

### Prerequisites
- Python **3.9+**
- GitHub Copilot CLI (installed & authenticated)

```bash
## 🔧 Installation

Clone the repository and install locally in editable mode:

```bash
git clone https://github.com/<your-username>/prodguard.git
cd prodguard
pip install -e .
```

Verify installation:

```bash
prodguard --help
```

---

## 🚀 Usage

### 🔍 Analyze a shell command

Analyze potentially dangerous shell commands **before** running them in production.

```bash
prodguard analyze "rm -rf /var/log"
```

Other examples:

```bash
prodguard analyze "chmod 777 /etc/passwd"
prodguard analyze "docker system prune -a"
prodguard analyze "kubectl delete pod --all"
```

---

### 🧮 Analyze a SQL query

ProdGuard can analyze SQL queries for:

* Missing `WHERE` clauses
* Full table scans
* Data loss risk
* Performance and cost impact

```bash
prodguard analyze "DELETE FROM users;"
```

Another example:

```bash
prodguard analyze "SELECT * FROM orders;"
```



### 📘 View built-in documentation

ProdGuard includes built-in documentation so you don’t have to leave the terminal.

```bash
prodguard docs
```

