# IBM Quantum Account Setup Guide

A detailed, step-by-step guide to creating your free IBM Quantum account and connecting it to this project.

---

## Table of Contents

1. [Create Your IBM Quantum Account](#1-create-your-ibm-quantum-account)
2. [Navigate the IBM Quantum Platform](#2-navigate-the-ibm-quantum-platform)
3. [Get Your API Token](#3-get-your-api-token)
4. [Configure Your Local Environment](#4-configure-your-local-environment)
5. [Verify Your Setup](#5-verify-your-setup)
6. [Understanding Your Account](#6-understanding-your-account)
7. [Troubleshooting](#7-troubleshooting)

---

## 1. Create Your IBM Quantum Account

### Step 1.1: Go to IBM Quantum Platform

Open your browser and navigate to:

🔗 **[https://quantum.cloud.ibm.com/](https://quantum.cloud.ibm.com/)**

### Step 1.2: Sign Up or Log In

You'll see a page with options to sign in. You can:

**Option A: Create an IBMid** (Recommended)
1. Click **"Create an IBMid account"**
2. Fill in your email address
3. Create a password (min 8 characters, must include number and letter)
4. Accept the terms and conditions
5. Click **"Create account"**
6. Check your email for a verification link
7. Click the verification link to activate your account

**Option B: Sign in with Google**
1. Click **"Sign in with Google"**
2. Select your Google account
3. Grant permissions
4. Done!

**⏱️ Time**: About 3-5 minutes

---

## 2. Navigate the IBM Quantum Platform

After logging in, you'll see the IBM Quantum Platform dashboard.

### Key Areas:

| Section | What It's For |
|---------|---------------|
| **Dashboard** | Overview of your account and recent jobs |
| **Compute Resources** | List of available quantum computers |
| **Jobs** | Your submitted and completed quantum jobs |
| **Instances** | Your service instances (for API access) |
| **Account Settings** | Your profile and API token |

### Step 2.1: Create a Service Instance

If this is your first time, you need to create a service instance:

1. Click **"Instances"** in the left sidebar
2. Click **"Create instance"**
3. Select **"Open Plan"** (free tier)
4. Choose a region (default is fine)
5. Click **"Create"**

Your instance is now ready!

---

## 3. Get Your API Token

Your API token is how your Python code authenticates with IBM Quantum.

### Step 3.1: Access Your API Token

1. Click your **profile icon** (top right corner)
2. Click **"Manage account"**
3. Scroll down to the **"API token"** section

### Step 3.2: Copy Your Token

1. If you see **"Generate token"**, click it
2. Click the **copy icon** next to your token
3. **Save it somewhere safe** (you'll need it in the next step)

⚠️ **Security Warning**: 
- Treat your API token like a password
- Never share it publicly
- Never commit it to git
- Never include it in screenshots

---

## 4. Configure Your Local Environment

Now let's connect your local project to IBM Quantum.

### Option A: Environment Variable (Recommended)

Environment variables are secure and work with all tools.

**Windows PowerShell**:
```powershell
# Set for current session only
$env:IBM_QUANTUM_TOKEN = "paste-your-token-here"

# To make permanent, add to your profile:
notepad $PROFILE
# Add this line: $env:IBM_QUANTUM_TOKEN = "your-token"
```

**Windows Command Prompt**:
```cmd
set IBM_QUANTUM_TOKEN=paste-your-token-here

# To make permanent: 
# System Properties → Environment Variables → New User Variable
```

**macOS / Linux**:
```bash
# Set for current session
export IBM_QUANTUM_TOKEN="paste-your-token-here"

# To make permanent, add to ~/.bashrc or ~/.zshrc:
echo 'export IBM_QUANTUM_TOKEN="your-token"' >> ~/.bashrc
source ~/.bashrc
```

### Option B: Save to Disk (One-Time Setup)

Qiskit can save your credentials locally:

```bash
python -c "from qiskit_ibm_runtime import QiskitRuntimeService; QiskitRuntimeService.save_account(channel='ibm_quantum_platform', token='paste-your-token-here')"
```

This saves your token to `~/.qiskit/qiskit-ibm.json`.

**Pros**: Only need to do once
**Cons**: Token is stored in a file on your computer

### Option C: Pass Token Directly in Code (NOT Recommended)

```python
# DON'T DO THIS - token will be visible in your code!
service = QiskitRuntimeService(channel="ibm_quantum_platform", token="hardcoded-token")
```

❌ This is insecure — your token would be committed to git!

---

## 5. Verify Your Setup

Let's confirm everything works.

### Step 5.1: Activate Your Environment

```bash
# Windows PowerShell
.venv\Scripts\Activate.ps1

# macOS/Linux
source .venv/bin/activate
```

### Step 5.2: Test the Connection

```bash
python -c "
import os
from qiskit_ibm_runtime import QiskitRuntimeService
token = os.environ.get('IBM_QUANTUM_TOKEN')
service = QiskitRuntimeService(channel='ibm_quantum_platform', token=token)
print('✅ Connected to IBM Quantum!')
print(f'Available backends: {[b.name for b in service.backends()[:3]]}...')
"
```

### Expected Output

```
✅ Connected to IBM Quantum!
Available backends: ['ibm_brisbane', 'ibm_kyiv', 'ibm_sherbrooke']...
```

If you see this, you're all set! 🎉

---

## 6. Understanding Your Account

### Free Tier (Open Plan)

The Open Plan is completely free and includes:

| Feature | Limit |
|---------|-------|
| **Access** | All available IBM Quantum systems |
| **Queue Priority** | Lower (paid plans run first) |
| **Monthly Minutes** | 10 minutes of quantum processing time |
| **Support** | Community forums |

**10 minutes is plenty for learning** — simple circuits take just seconds of quantum time.

### Queue Times

When you submit a job, it enters a queue. Wait times depend on:
- Time of day (quieter during US night hours)
- Current demand
- Your plan tier

Typical wait: 1-10 minutes for free tier.

### Available Quantum Computers

IBM regularly updates their fleet. Current systems include:
- **ibm_brisbane** — 127 qubits
- **ibm_kyiv** — 127 qubits  
- **ibm_sherbrooke** — 127 qubits

The project automatically selects the least busy system.

---

## 7. Troubleshooting

### "IBMNotAuthorizedError: Invalid token"

**Cause**: Your token is wrong or expired.

**Fix**:
1. Go to [IBM Quantum Platform](https://quantum.cloud.ibm.com/)
2. Click your profile → Manage account
3. Regenerate your API token
4. Update your environment variable with the new token

### "No credentials found"

**Cause**: Token not set in environment.

**Fix**:
```bash
# Check if variable is set
echo $env:IBM_QUANTUM_TOKEN  # Windows PowerShell
echo $IBM_QUANTUM_TOKEN      # macOS/Linux
```

If empty, set it again (see Step 4).

### "Cannot find instance"

**Cause**: No service instance created.

**Fix**:
1. Go to IBM Quantum Platform → Instances
2. Click "Create instance"
3. Select Open Plan
4. Try connecting again

### "Connection timeout" or "Network error"

**Cause**: Internet connection issue or firewall.

**Fix**:
- Check your internet connection
- If behind a corporate firewall, you may need to configure proxy settings
- Use the local simulator as a workaround:
  ```python
  from qiskit.primitives import StatevectorSampler
  sampler = StatevectorSampler()  # Works offline
  ```

### "No backends available"

**Cause**: All quantum computers are under maintenance.

**Fix**:
- Check [IBM Quantum status page](https://quantum.cloud.ibm.com/)
- Wait and try again later
- Use the local simulator in the meantime

### "Job failed"

**Cause**: Hardware error or circuit too complex.

**Fix**:
- Try submitting again (hardware errors are sometimes transient)
- Try a different backend
- Simplify your circuit (fewer qubits/gates)

---

## Next Steps

Now that you're set up:

1. ✅ Run the real hardware demo:
   ```bash
   python quantum_demo/examples/03_hello_quantum.py
   ```

2. 📚 Explore [IBM Quantum Learning](https://learning.quantum.ibm.com/) for free courses

3. 🧪 Experiment with your own circuits!

---

## Need Help?

- **IBM Quantum Community**: [Qiskit Slack](https://qiskit.slack.com/)
- **Documentation**: [quantum.cloud.ibm.com/docs](https://quantum.cloud.ibm.com/docs)
- **Qiskit Issues**: [github.com/Qiskit/qiskit](https://github.com/Qiskit/qiskit)
