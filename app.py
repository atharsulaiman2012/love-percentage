import time
import streamlit as st

# Page configuration
st.set_page_config(page_title="Ultimate Love Calculator", page_icon="💖")

# Title and Intro
st.title("💖 Ultimate Love Calculator 💖")
st.write(
    "Enter your name, your crush's name, and how they act around you to reveal"
    " your true compatibility!"
)

st.divider()

# 1. Input fields
col1, col2 = st.columns(2)
with col1:
  your_name = st.text_input("Your Name", placeholder="e.g., Alex")
with col2:
  crush_name = st.text_input("Crush's Name", placeholder="e.g., Sam")

behavior = st.text_area(
    f"How does {crush_name if crush_name else 'your crush'} behave around you?",
    placeholder=(
        "e.g., Smiles a lot, laughs at my jokes, texts me first, makes eye"
        " contact..."
    ),
)

# 2. Calculate button
if st.button("Calculate Love Percentage 💘", use_container_width=True):
  if not your_name.strip() or not crush_name.strip():
    st.warning("⚠️ Please enter both your name and your crush's name first!")
  else:
    # Fun loading spinner
    with st.spinner("Analyzing heartbeats and reading the stars... ✨"):
      time.sleep(1.5)

    # Base score from names (consistent for the same two names)
    combined_names = (your_name + crush_name).lower().replace(" ", "")
    base_score = sum(ord(char) for char in combined_names) % 51 + 30

    # Behavior keyword analysis
    behavior_lower = behavior.lower()
    positive_signs = [
        "smile",
        "laugh",
        "eye contact",
        "stare",
        "blush",
        "touch",
        "hug",
        "text",
        "call",
        "nice",
        "kind",
        "sweet",
        "flirt",
        "talk",
        "care",
        "listen",
        "compliment",
        "help",
        "hang out",
        "first",
    ]
    negative_signs = [
        "ignore",
        "cold",
        "mean",
        "rude",
        "avoid",
        "dry",
        "ghost",
        "busy",
        "friendzone",
        "bro",
        "hate",
        "annoyed",
        "leave",
        "never",
    ]

    behavior_bonus = 0
    found_green_flags = []
    found_red_flags = []

    for word in positive_signs:
      if word in behavior_lower:
        behavior_bonus += 7
        found_green_flags.append(word)

    for word in negative_signs:
      if word in behavior_lower:
        behavior_bonus -= 10
        found_red_flags.append(word)

    # Final percentage (clamped between 1% and 100%)
    final_percentage = max(1, min(100, base_score + behavior_bonus))

    # 3. Display Results
    st.divider()
    st.subheader(f"💘 {your_name.title()} + {crush_name.title()} 💘")

    # Visual progress bar & big metric
    st.progress(final_percentage / 100)
    st.metric(label="Love Compatibility Score", value=f"{final_percentage}%")

    # Custom Verdicts & Animations
    if final_percentage >= 85:
      st.balloons()
      st.success("💍 **Verdict:** Soulmates! Make your move right now!")
    elif final_percentage >= 65:
      st.success(
          "😉 **Verdict:** Strong spark! There is definitely a solid chance."
      )
    elif final_percentage >= 40:
      st.info(
          "🤔 **Verdict:** Mixed signals. Keep hanging out and see where it"
          " goes!"
      )
    else:
      st.error(
          "😬 **Verdict:** Tough crowd... might just be friends for now."
      )

    # Show detected signs if behavior was entered
    if found_green_flags:
      st.write(f"✅ **Green flags detected:** {', '.join(found_green_flags)}")
    if found_red_flags:
      st.write(f"🚩 **Red flags detected:** {', '.join(found_red_flags)}")
