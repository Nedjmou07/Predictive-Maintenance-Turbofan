# Catching Engines Before They Break

Hey, I'm Agti Nedjemeddine — an aspiring data scientist with a fascination for heavy machinery and the numbers that keep it running. This project is my love letter to **Industry 4.0**: teaching a computer to hear the early whispers of a failing turbofan engine, so maintenance crews can act before anyone even notices.

## Why This Matters
Imagine a factory floor. A jet engine on a test stand. Without warning, it fails — production stops, contracts slip, money burns. Now imagine the same engine, but this time sensors have been tracking its every vibration, temperature spike, and pressure change. And a model says: *"Hey, this one's going to fail in the next 30 cycles. Fix it on Friday."* 

That's what I built. No black magic, just data.

## The Data Behind the Story
I used NASA's open CMAPSS dataset — specifically the FD001 subset: 100 engines, each running until failure, with 21 different sensor readings telling me how they're doing. It's like having a health tracker for every engine, and all the data is free and public.

## How I Tackled It
1. **I listened first.** Before writing any model, I spent time just looking at how sensors behave as engines wear down. Some rise, some fall, some spike. Pure EDA curiosity.
2. **Then I taught the computer to remember.** Engines don't decide to fail in a single moment. So I gave the model a 30-cycle memory — rolling averages, variations, highs and lows — so it could spot slow trends. That turned 21 sensors into 84 meaningful features.
3. **I trained a sharp classifier.** Using XGBoost, I built a model that shouts *"Failure coming!"* with 30 cycles of warning. I handled the fact that failures are rare with a simple class balancing trick.
4. **I made it explainable.** Nobody trusts a black box in a factory. Using SHAP, I can show exactly which sensor patterns scared the model — like a sudden drop in sensor 4 or a weird rise in sensor 11. Engineers can look at those and go, "Yeah, that makes sense."
5. **I packaged it for decision-makers.** Every prediction, every probability, lives in a clean CSV ready to be visualized in Tableau — so a maintenance manager can glance at a dashboard and plan their week.

## The Results (the Numbers Part)
These results are from the validation set — engines the model never saw during training.

| Engine State     | Precision | Recall | F1‑score | How Many Cycles |
|------------------|-----------|--------|----------|-----------------|
| Healthy          | 0.99      | 0.98   | 0.98     | 3,450           |
| About to Fail    | 0.87      | 0.95   | 0.91     | 620             |

**Overall accuracy:** 97%  
That recall number? **95%** — only 34 impending failures slipped through. In the real world, that's a massive safety net.

The features that matter most, according to SHAP:
- `sensor_11_mean` (a thermal measurement)
- `sensor_4_std` (variability in a pressure reading)
- `sensor_2_mean` (a core speed indicator)

These line up with what physical engineers expect.

## Want to Run It Yourself?
1. Clone this repo
2. Install the few packages: `pip install -r requirements.txt`
3. Walk through the notebooks in order — they're friendly and commented:
   - `01_EDA.ipynb` → Explore the data and define the problem
   - `02_feature_engineering_modeling.ipynb` → Build features, train model, explain it
4. Check `data/dashboard_data.csv` — plug it into Tableau and go wild

## What's Next?
I'm currently looking for my next challenge — ideally as a Data Scientist or Data Analyst , where manufacturing and energy companies are hungry for people who can bridge data and engineering. If you're working on predictive maintenance, condition monitoring, or just love running machinery, let's talk.

📊 Tableau Dashboard: *https://turbofan-predictive-maintenance.streamlit.app/*

🔗 [LinkedIn](https://www.linkedin.com/in/nedjemeddine-agti-072662316/)

Built with care, a lot of curiosity, and a keyboard that's now slightly worn out.