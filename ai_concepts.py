# ai_concepts.py
# Simple Python demos of AI, ML, and DL concepts (FR-13, FR-14)
# No external AI libraries or trained models are used here.

from datetime import datetime


def recommend_activity(user_name, hour=None):
    # AI concept: Rule-based decision making using if-elif-else
    # ML analogy: Simple classification / decision tree based on time of day
    if hour is None:
        hour = datetime.now().hour
        label = f"current hour {hour}:00"
    else:
        label = f"test hour {hour}:00"

    if 5 <= hour < 9:
        suggestion = "have breakfast and plan your tasks for the day"
    elif 9 <= hour < 12:
        suggestion = "focus on your most important study or coding work"
    elif 12 <= hour < 14:
        suggestion = "take a lunch break and rest your eyes"
    elif 14 <= hour < 17:
        suggestion = "practice coding problems or work on project tasks"
    elif 17 <= hour < 20:
        suggestion = "go for a walk, exercise, or take a breather"
    elif 20 <= hour < 22:
        suggestion = "have dinner and do a quick revision"
    else:
        suggestion = "get some proper sleep so you feel fresh tomorrow"

    return f"[Rule-Based AI Demo - {label}] {user_name}, you should {suggestion}."


def step_activation(value):
    # DL concept: Step activation function (outputs 1 if positive, else 0)
    if value > 0:
        return 1
    else:
        return 0


def get_number(prompt):
    # Helper to safely take numeric input without crashing
    while True:
        raw = input(prompt).strip()
        try:
            return float(raw)
        except ValueError:
            print("Assistant: Please enter a number (like 7 or 4.5).")


def perceptron_demo(user_name):
    # DL concept: Single artificial neuron (Perceptron) + forward propagation
    # Formula: output = activation(x1*w1 + x2*w2 + x3*w3 + bias)

    # Fixed weights and bias chosen for a "Should I study right now?" decision
    w_energy = 0.6       # more energy helps
    w_interest = 0.5     # more interest helps
    w_distraction = -0.7 # more distraction hurts
    bias = -2.5          # minimum threshold offset

    # Second neuron (simple hidden-layer -> output-layer analogy)
    layer2_weight = 1.0
    layer2_bias = -0.5

    print("\n--- Simple Perceptron Demo (DL Concept) ---")
    print("Question: Should you start a focused study session right now?")
    print("Rate these from 0 to 10:")

    energy = get_number("  1. Energy level (0-10): ")
    interest = get_number("  2. Interest level (0-10): ")
    distraction = get_number("  3. Distraction level (0-10): ")

    # Layer 1 calculation (forward propagation)
    weighted_sum = (energy * w_energy) + (interest * w_interest) + (distraction * w_distraction) + bias
    layer1_out = step_activation(weighted_sum)

    # Layer 2 calculation taking Layer 1's output as input
    layer2_sum = (layer1_out * layer2_weight) + layer2_bias
    final_output = step_activation(layer2_sum)

    if final_output == 1:
        decision = "1 (YES - good time to focus!)"
    else:
        decision = "0 (NO - take a short break or clear distractions first.)"

    return (
        f"\n[Perceptron Result for {user_name}]\n"
        f"  Weighted Sum = ({energy}*{w_energy}) + ({interest}*{w_interest}) + "
        f"({distraction}*{w_distraction}) + ({bias}) = {round(weighted_sum, 2)}\n"
        f"  Layer 1 Output (step activation): {layer1_out}\n"
        f"  Final Output (Layer 2): {decision}"
    )
