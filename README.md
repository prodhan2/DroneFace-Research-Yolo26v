# 🚁 ড্রোন ফেস ডিটেকশন রিসার্চ - YOLOv26

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![PyTorch](https://img.shields.io/badge/PyTorch-2.0+-red.svg)](https://pytorch.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

> ড্রোন থেকে তোলা ছবিতে মুখ শনাক্তকরণ এবং ট্র্যাকিং এর জন্য অত্যাধুনিক YOLOv26 আর্কিটেকচার ব্যবহার করে তৈরি উন্নত সিস্টেম

## 📋 সংক্ষিপ্ত বিবরণ

এই গবেষণা প্রকল্পটি বিশেষভাবে ড্রোন থেকে ধারণকৃত ছবির জন্য ডিজাইন করা মুখ শনাক্তকরণ অ্যালগরিদম উন্নয়ন এবং অপটিমাইজেশনের উপর কেন্দ্রীভূত। সিস্টেমটি YOLOv26 এর উন্নত আর্কিটেকচার ব্যবহার করে চ্যালেঞ্জিং আকাশ থেকে নজরদারি পরিস্থিতিতে উচ্চ নির্ভুলতা অর্জন করে।

### মূল বৈশিষ্ট্যসমূহ

- 🎯 **উচ্চ-নির্ভুল শনাক্তকরণ**: আকাশ থেকে মুখ শনাক্তকরণের জন্য অপটিমাইজড YOLOv26 মডেল
- 🔄 **রিয়েল-টাইম ট্র্যাকিং**: ড্রোন ফুটেজের জন্য মাল্টি-অবজেক্ট ট্র্যাকিং সক্ষমতা
- 📊 **ব্যাপক মূল্যায়ন**: একাধিক ড্রোন ডেটাসেটে বিস্তৃত পরীক্ষা
- 🚀 **পারফরম্যান্স অপটিমাইজড**: এজ ডিপ্লয়মেন্টের জন্য দক্ষ ইনফারেন্স
- 📈 **সুপার রেজোলিউশন**: উন্নত শনাক্তকরণের জন্য ছবির মান বৃদ্ধি

## 🏗️ প্রজেক্ট স্ট্রাকচার

```
DroneFace-Research-Yolo26v/
├── Learn/Drone_Face_Research/     # মূল গবেষণা বাস্তবায়ন
│   ├── 02_dataset_prep.ipynb      # ডেটাসেট প্রস্তুতি পাইপলাইন
│   ├── 03_model_training.ipynb    # মডেল ট্রেনিং ওয়ার্কফ্লো
│   ├── 04_super_resolution.ipynb  # ছবি উন্নতকরণ কৌশল
│   ├── 05_tracking.ipynb          # অবজেক্ট ট্র্যাকিং বাস্তবায়ন
│   ├── 06_evaluation.ipynb        # পারফরম্যান্স মূল্যায়ন
│   ├── datasets/                  # ট্রেনিং এবং টেস্টিং ডেটাসেট
│   ├── docs/                      # ডকুমেন্টেশন এবং গাইড
│   └── future_improvements/       # পরিকল্পিত উন্নতি
├── paper/                         # গবেষণা পত্র এবং চিত্র
└── README.md                      # এই ফাইল
```

## 🚀 শুরু করা যাক

### প্রয়োজনীয় সফটওয়্যার

```bash
Python 3.8+
PyTorch 2.0+
CUDA 11.8+ (GPU acceleration এর জন্য)
```

### ইনস্টলেশন

১. **রিপোজিটরি ক্লোন করুন**
```bash
git clone https://github.com/prodhan2/DroneFace-Research-Yolo26v.git
cd DroneFace-Research-Yolo26v
```

২. **ভার্চুয়াল এনভায়রনমেন্ট তৈরি করুন**
```bash
python -m venv .venv
source .venv/bin/activate  # Windows এ: .venv\Scripts\activate
```

৩. **ডিপেন্ডেন্সি ইনস্টল করুন**
```bash
pip install -r requirements.txt
```

### দ্রুত শুরু

```bash
# গবেষণা ডিরেক্টরিতে যান
cd Learn/Drone_Face_Research

# ট্রেনিং চালান
python train_yolo26_combined.py --config config.yaml

# ট্রেনিং স্ট্যাটাস চেক করুন
python check_training_status.py
```

## 📊 ডেটাসেট

এই প্রজেক্টে একাধিক ড্রোন-ভিত্তিক মুখ শনাক্তকরণ ডেটাসেট ব্যবহার করা হয়েছে:

- **AreoFace-RU**: আকাশ থেকে মুখ শনাক্তকরণ ডেটাসেট
- **VisDrone**: বৃহৎ আকারের ড্রোন ইমেজারি ডেটাসেট
- **WIDER Face**: সাধারণ মুখ শনাক্তকরণ বেঞ্চমার্ক
- **Real-world Test Set**: কাস্টম সংগৃহীত ড্রোন ফুটেজ

## 🎯 মডেল পারফরম্যান্স

| মডেল | ডেটাসেট | mAP@0.5 | FPS |
|-------|---------|---------|-----|
| YOLOv26-Base | AreoFace | TBD | TBD |
| YOLOv26-Fine-tuned | Combined | TBD | TBD |

*ট্রেনিং সম্পূর্ণ হলে ফলাফল আপডেট করা হবে*

## 📖 ডকুমেন্টেশন

বিস্তারিত ডকুমেন্টেশন `Learn/Drone_Face_Research/docs/` ডিরেক্টরিতে পাওয়া যাবে:

- [ট্রেনিং গাইড](Learn/Drone_Face_Research/START_FINE_TUNING.md)
- [দ্রুত শুরু](Learn/Drone_Face_Research/QUICK_START_FINE_TUNING.md)
- [ফলাফল বিশ্লেষণ](Learn/Drone_Face_Research/FINAL_RESULTS_ANALYSIS.md)
- [পরবর্তী পদক্ষেপ](Learn/Drone_Face_Research/NEXT_STEPS_ROADMAP.md)

## 🔬 গবেষণা পত্র

গবেষণা পত্র এবং সংশ্লিষ্ট উপকরণ `paper/` ডিরেক্টরিতে পাওয়া যাবে, যার মধ্যে রয়েছে:

- সম্পূর্ণ পেপার পাণ্ডুলিপি
- পরীক্ষামূলক ফলাফল
- আর্কিটেকচার ডায়াগ্রাম
- পারফরম্যান্স ভিজুয়ালাইজেশন

## 🛠️ ডেভেলপমেন্ট

### কাস্টম মডেল ট্রেনিং

```bash
# আপনার ডেটাসেট প্রস্তুত করুন
python combine_datasets.py

# ট্রেন/ভ্যাল স্প্লিট তৈরি করুন
python create_train_split.py

# ট্রেনিং শুরু করুন
python train_yolo26_combined.py
```

### মূল্যায়ন

```bash
# টেস্ট সেটে মূল্যায়ন চালান
jupyter notebook 06_evaluation.ipynb
```

## 📈 ভবিষ্যত উন্নতি

পরিকল্পিত উন্নতি এবং গবেষণা দিকনির্দেশনার জন্য [NEXT_STEPS_ROADMAP.md](Learn/Drone_Face_Research/NEXT_STEPS_ROADMAP.md) দেখুন।

## 🤝 অবদান

অবদান স্বাগত! অনুগ্রহ করে একটি Pull Request জমা দিতে দ্বিধা করবেন না।

## 📝 লাইসেন্স

এই প্রজেক্টটি MIT লাইসেন্সের অধীনে লাইসেন্সপ্রাপ্ত - বিস্তারিত জানতে [LICENSE](LICENSE) ফাইল দেখুন।

## 👤 লেখক

**prodhan2**
- ইমেইল: ru.cse29@gmail.com
- GitHub: [@prodhan2](https://github.com/prodhan2)

## 🙏 কৃতজ্ঞতা স্বীকার

- YOLOv26 আর্কিটেকচার এবং প্রি-ট্রেইনড মডেল
- AreoFace-RU ডেটাসেট অবদানকারী
- VisDrone ডেটাসেট টিম
- ওপেন-সোর্স কম্পিউটার ভিশন কমিউনিটি

## 📧 যোগাযোগ

প্রশ্ন বা সহযোগিতার সুযোগের জন্য, অনুগ্রহ করে যোগাযোগ করুন:
- ইমেইল: ru.cse29@gmail.com
- GitHub Issues: [একটি ইস্যু তৈরি করুন](https://github.com/prodhan2/DroneFace-Research-Yolo26v/issues)

---

⭐ এই গবেষণা যদি আপনার কাজে লাগে, তাহলে অনুগ্রহ করে একটি স্টার দিন!
