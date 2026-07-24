# Build Your First AI Agent (LangChain + Groq) — Beginner Tutorial
 
**Rane AI Labs · Episode 2**
 
In Episode 1, we covered what an AI agent actually is. In this episode, we build one — a real, working AI agent, running on your own laptop, completely free, using LangChain and Groq.
 
This isn't a massive project — it's deliberately simple, so you can see exactly how an agent thinks, decides, and acts, line by line. By the end, you'll understand the actual mechanics behind every "impressive" AI agent demo you've seen online.
 
## 📺 Watch the Video
 
[▶️ Watch on YouTube] https://youtu.be/k97AjkLVceQ
 
## What You'll Learn
 
- ✅ How to get a free Groq API key
- ✅ How to turn a normal Python function into a tool an agent can use
- ✅ How LangChain's `create_agent()` wires together the Brain, Hands, and Loop
- ✅ Why the docstring on a tool matters more than you'd think
- ✅ How to actually run and see the agent's Plan → Act → Observe → Repeat loop happen live
## 🛠️ Tools Used
 
- **LangChain** — agent framework
- **Groq** (Llama 3.3 70B) — fast LLM inference
## 🚀 Getting Started
 
### 1. Clone this repo
```bash
git clone https://github.com/your-username/your-repo-name.git
cd your-repo-name
```
 
### 2. Install dependencies
```bash
pip install langchain langchain-groq
```
 
### 3. Get a free Groq API key
Sign up at [console.groq.com/keys](https://console.groq.com/keys) and generate a key.
 
### 4. Add your API key
Open `first_agent.py` and replace the placeholder:
```python
os.environ["GROQ_API_KEY"] = "your-groq-api-key-here"
```
 
### 5. Run it
```bash
python first_agent.py
```
 
## 📁 What's in This Repo
 
| File | Description |
|---|---|
| `first_agent.py` | The complete agent code from the video |

 
## 🔜 Coming Next
 
We go one level up — using **LangGraph** to actually control an agent's flow like a flowchart, instead of letting it decide everything on its own. This is the step that takes you from "cool toy" to "production system."
 
[Subscribe on YouTube] https://youtube.com/@raneailabs?si=ZV3jiP-jW50qRhkB so you don't miss it.
 
## 💬 Feedback
 
What tool should the next agent use? Open an issue or drop a comment on the video — I read every one.
 
## 📌 About This Channel
 
**Rane AI Labs** is where you learn to build and deploy real AI agents — from core theory, to mini projects, to full end-to-end systems shipped on Azure. New videos every week.
 
- 👉 [Subscribe] https://youtube.com/@raneailabs?si=ZV3jiP-jW50qRhkB
- 📩 Business inquiries: raneailabs@outlook.com
---
 
`#AIAgents` `#LangChain` `#Groq` `#AItutorial` `#Python` `#ArtificialIntelligence` `#AIforBeginners`
