import random

from vita_nlu import VitaNLU
from symptom_checker import extract_symptoms, assess_symptoms

PRIVACY_NOTE = (
    "\n\n🔒 Privacy: Your messages are processed only for this demo session. "
    "Do not share your full name, address, or any highly sensitive information here."
)


class VitaAIChatbot:
    def __init__(self):
        self.nlu = VitaNLU()

    def get_response(self, user_input: str) -> str:
        tag, confidence = self.nlu.predict_intent(user_input)
        text = user_input.lower()

        # --- Emergency intent: always hard-stop to emergency advice ---
        if tag == "emergency":
            responses = self.nlu.get_responses_for_tag(tag)
            return random.choice(responses) + PRIVACY_NOTE

        # --- Symptom check intent, with overrides for diet / medication ---
        if tag == "symptom_check":
            symptoms = extract_symptoms(user_input)

            lifestyle_keywords = [
                "diet", "balanced diet", "eat healthy", "what should i eat",
                "meal plan", "nutrition", "diet plan"
            ]
            medication_keywords = [
                "medicine", "medication", "tablet", "pill", "capsule",
                "self medicate", "self-medicate", "paracetamol",
                "antibiotic", "dose"
            ]

            # No symptoms detected → maybe it's actually diet or medication safety
            if not symptoms:
                if any(k in text for k in lifestyle_keywords):
                    return self._lifestyle_advice(user_input) + PRIVACY_NOTE

                if any(k in text for k in medication_keywords):
                    return self._medication_safety_advice(user_input) + PRIVACY_NOTE

                # Otherwise, generic "describe your symptoms" flow
                assessment = assess_symptoms(symptoms)
                base_responses = self.nlu.get_responses_for_tag(tag)
                base = random.choice(base_responses)
                return base + " " + assessment["message"] + PRIVACY_NOTE

            # Normal symptom flow when we actually found symptoms
            assessment = assess_symptoms(symptoms)

            if assessment["severity"] == "unknown":
                base_responses = self.nlu.get_responses_for_tag(tag)
                base = random.choice(base_responses)
                return base + " " + assessment["message"] + PRIVACY_NOTE
            else:
                base = "I detected possible symptoms: " + ", ".join(symptoms) + ". "
                return base + assessment["message"] + PRIVACY_NOTE

        # --- Lifestyle intent ---
        if tag == "lifestyle":
            return self._lifestyle_advice(user_input) + PRIVACY_NOTE

        # --- Medication safety intent ---
        if tag == "medication_safety":
            return self._medication_safety_advice(user_input) + PRIVACY_NOTE

        # --- Greeting / thanks / goodbye / fallback ---
        responses = self.nlu.get_responses_for_tag(tag)
        return random.choice(responses) + PRIVACY_NOTE

    # ---------------------------------------------------------------------
    # LIFESTYLE ADVICE
    # ---------------------------------------------------------------------
    def _lifestyle_advice(self, user_input: str) -> str:
        text = user_input.lower()

        disclaimer = (
            "⚠️ This is general wellness advice. If you have a medical condition, "
            "follow your doctor's recommendations."
        )

        # Sleep
        if "sleep" in text:
            lines = [
                "Tips for better sleep:",
                "• Keep a fixed sleep and wake-up time, even on weekends.",
                "• Avoid screens (mobile, laptop, TV) at least 30–60 minutes before bed.",
                "• Reduce caffeine in the evening (tea, coffee, energy drinks).",
                "• Keep your room dark, quiet, and comfortably cool.",
                "• Use the bed mainly for sleep, not for long scrolling or studying.",
                "",
                disclaimer
            ]
            return "\n".join(lines)

        # Stress
        if "stress" in text:
            lines = [
                "Simple ways to reduce stress:",
                "• Take short breaks during long study or work sessions.",
                "• Try deep breathing: slow inhale, hold, slow exhale for a few minutes.",
                "• Go for a short walk or do light stretching.",
                "• Write down your worries and plan small, realistic steps.",
                "• Talk to someone you trust if things feel heavy.",
                "",
                disclaimer
            ]
            return "\n".join(lines)

        # Weight loss
        if "lose weight" in text or "weight loss" in text:
            lines = [
                "Healthy weight loss guidance:",
                "• Focus on a balanced diet: more fruits, vegetables, pulses, and whole grains.",
                "• Reduce sugary drinks, junk food, and deep-fried snacks.",
                "• Add regular movement: brisk walking, light workouts, or any activity you enjoy.",
                "• Sleep properly; poor sleep affects weight and cravings.",
                "• Avoid crash diets or extreme fasting — they can be harmful.",
                "",
                disclaimer
            ]
            return "\n".join(lines)

        # Weight gain
        if "gain weight" in text or "weight gain" in text:
            lines = [
                "Healthy weight gain guidance:",
                "• Add calorie-dense but healthy foods: nuts, seeds, dairy (if you tolerate it), nut butters.",
                "• Eat 3 main meals plus 1–2 healthy snacks.",
                "• Include protein in every meal (dal, beans, paneer, eggs, etc.).",
                "• Do light strength training to build muscle, not only fat.",
                "",
                disclaimer
            ]
            return "\n".join(lines)

        # Diet / healthy eating
        if "diet" in text or "healthy" in text or "eat" in text or "nutrition" in text:
            lines = [
                "General tips for a balanced, healthy diet:",
                "• Base your meals on whole foods: vegetables, fruits, pulses, whole grains.",
                "• Include a source of protein regularly (dal, beans, paneer, curd, eggs, etc.).",
                "• Limit ultra-processed foods and very sugary drinks.",
                "• Do not skip meals regularly; it can lead to overeating later.",
                "• Drink enough water throughout the day.",
                "",
                disclaimer
            ]
            return "\n".join(lines)

        # Generic lifestyle
        lines = [
            "Good health basics:",
            "• Regular sleep (7–9 hours for most adults).",
            "• Balanced diet with whole foods, less junk, and enough water.",
            "• Daily movement: walking, stretching, or exercise.",
            "• Manage stress with breaks, hobbies, and social support.",
            "",
            disclaimer
        ]
        return "\n".join(lines)

    # ---------------------------------------------------------------------
    # MEDICATION SAFETY ADVICE
    # ---------------------------------------------------------------------
    def _medication_safety_advice(self, user_input: str) -> str:
        disclaimer = (
            "⚠️ I cannot prescribe or approve medicines for you. "
            "For any specific tablet, dose, or combination, talk to a doctor or pharmacist."
        )

        lines = []
        lines.append("Here are some general medicine safety rules:\n")
        lines.append("• Avoid self-medicating with strong drugs like antibiotics, steroids, or sleeping pills.")
        lines.append("• Always read the label and follow the dose written on the pack or by your doctor.")
        lines.append("• Do not mix medicines with alcohol without checking with a professional.")
        lines.append("• Never use someone else’s prescription, even if symptoms look similar.")
        lines.append("• If you have kidney, liver, heart problems, or are pregnant, never start new medicines on your own.")
        lines.append("• If you get rash, swelling, breathing difficulty, or severe reaction after a medicine, seek urgent medical help.\n")
        lines.append("When to avoid self-medication completely:")
        lines.append("• Severe chest pain, trouble breathing, heavy bleeding, sudden weakness or confusion.")
        lines.append("• High fever in very young children, elderly people, or lasting many days.")
        lines.append("• Any strong pain or symptom that is new and unexplained.\n")
        lines.append("Remember:")
        lines.append("• Keep medicines away from children.")
        lines.append("• Don’t use expired medicines.")
        lines.append("• Don’t change dose or stop long-term medicines (like BP, diabetes) without your doctor.\n")
        lines.append(disclaimer)

        return "\n".join(lines)
