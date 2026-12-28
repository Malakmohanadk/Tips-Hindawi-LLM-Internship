# 🚀 [Tips Hindawi](https://www.tipshindawi.com/) Challenge (November–December) 2026

> 🏆 This repository is my official submission for the [ **Tips Hindawi** ](https://www.tipshindawi.com/) **Challenge (November–December) 2026**.

## 👤 Participant

| Field            | Value                                |
| ---------------- | ------------------------------------ |
| Full Name        | Malak Mohanad Gad                    |
| Project Name     | Check Receipt                        |
| GitHub Username  | Malakmohanadk                        |
| Challenge Batch  | November–December 2026                       |
| Training Program | Large Language Models (LLMs) Program |
| Organization     | [**Edrak for Ai**](https://edrak4ai.com/en)                         |

---

# 📖 Project Overview

Online sellers often deliver an order after seeing a payment screenshot, which may be edited, old or reused. **Check Receipt** compares the screenshot with the bank SMS and warns the seller when something is wrong.

---

# ✨ Features

* Reads the amount, date, time and reference number from a payment screenshot
* Extracts the same fields from the SMS and compares them with fixed rules
* Classifies the SMS as money received, money sent or advertisement
* Checks the SMS sender (single check) and detects reused reference numbers
* Checks many orders at once
* Gives safety tips from a PDF using RAG

---

# 🛠️ Technologies Used

| Part | Tools |
| --- | --- |
| Screenshot and SMS reading | Qwen2.5-VL-3B (4-bit quantization), LangChain, Pydantic |
| SMS classifier | Fine-tuned XLM-RoBERTa (Hugging Face Transformers) and Python rules |
| RAG | LangChain document loader and splitter, Chroma, BM25, Cross-Encoder reranker |
| Storage | SQLite |
| App | Streamlit, ngrok, Google Colab |

---

# ⚙️ Installation

1. Open the notebook in Google Colab and select a **T4 GPU** runtime.
2. Add a Colab secret named `NGROK_TOKEN` and allow notebook access.
3. Run all cells.
4. Upload `scam_tips.pdf` when asked.
5. Open the ngrok link printed by the last cell.

---

# 🚀 Usage

**Single order:** upload the screenshot, enter the SMS sender, paste the SMS and press **Verify payment**.

**Many orders:** under **Check many orders**, upload all screenshots, paste one SMS per line and press **Check all**.

Trusted sender names are listed in `TRUSTED_SENDERS` inside the notebook.

---

# 📸 Demo

A test receipt (not a real payment) that can be used to try the app:

<img src="test_receipt_300.png" alt="Test receipt" width="300">

Matching SMS (sender `BanK-AlAhly`):

```
تم إضافة تحويل لحظي لبطاقتكم مسبقة الدفع بمبلغ 300.00 جم رقم مرجعي 555123456789 يوم 12-10 الساعة 11:15
```

---

# 📈 Results

SMS classifier, tested on 36 synthetic messages with wording not used in training:

| Version | Accuracy |
| --- | --- |
| DistilBERT, 198 training messages | 66.7% |
| DistilBERT, 450 training messages | 77.8% |
| XLM-RoBERTa, 450 training messages | **86.1%** |

**Limitations:** the app helps the seller but does not prove that money arrived, so always check your bank or wallet app. Sender names can be faked, the bulk check does not check the sender, and the classifier was trained and tested on synthetic messages only.

---

# 🔮 Future Improvements

* Train and test the classifier on real, anonymized bank messages
* Check the sender in the bulk check
* Measure reading accuracy on more receipts from different apps

---

# 📚 About the Challenge

This project was developed as part of the [**Tips Hindawi**](https://www.tipshindawi.com/) **Challenge (November–December) 2026**.

[Tips Hindawi](https://www.tipshindawi.com/) is the internships department of [**Edrak for Ai**](https://edrak4ai.com/en), and the challenge encourages participants to build real-world projects, apply practical skills, and showcase their work through GitHub.

For more information about the challenge, training programs, and upcoming batches, visit the official [Tips Hindawi](https://www.tipshindawi.com/) website.

---

# 📄 License

This project is shared for educational and portfolio purposes.
