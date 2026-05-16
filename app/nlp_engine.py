from transformers import (
    AutoTokenizer,
    AutoModelForSeq2SeqLM
)

MODEL_NAME = "google/flan-t5-small"

tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)

model = AutoModelForSeq2SeqLM.from_pretrained(
    MODEL_NAME
)


def build_prompt(risk, shap_explanations):

    feature_context = []

    for item in shap_explanations:

        feature = item["feature"]
        effect = item["effect"]

        if feature == "sleep_hours":

            if "decreased" in effect:
                feature_context.append(
                    "reduced sleep duration"
                )
            else:
                feature_context.append(
                    "healthy sleep duration"
                )

        elif feature == "work_hours":

            if "increased" in effect:
                feature_context.append(
                    "elevated workload"
                )
            else:
                feature_context.append(
                    "balanced workload"
                )

        elif feature == "step_count":

            if "decreased" in effect:
                feature_context.append(
                    "reduced physical activity"
                )
            else:
                feature_context.append(
                    "consistent activity levels"
                )

        elif feature == "recovery_ratio":

            if "decreased" in effect:
                feature_context.append(
                    "weakened recovery patterns"
                )
            else:
                feature_context.append(
                    "stable recovery metrics"
                )

        elif feature == "fatigue_index":

            if "increased" in effect:
                feature_context.append(
                    "high fatigue indicators"
                )
            else:
                feature_context.append(
                    "healthy fatigue balance"
                )

    joined = ", ".join(feature_context)

    prompt = f"""
Generate one short wellness insight.

Risk level: {risk}

Indicators:
{joined}

Requirements:
- supportive
- concise
- human sounding
- non-medical
- one sentence only
"""
    return prompt
def generate_nlp_insight(risk, shap_explanations):

    prompt = build_prompt(
        risk,
        shap_explanations
    )

    inputs = tokenizer(
        prompt,
        return_tensors="pt",
        truncation=True
    )

    outputs = model.generate(
        **inputs,
        max_new_tokens=40
    )

    text = tokenizer.decode(
        outputs[0],
        skip_special_tokens=True
    )

    return text.strip()