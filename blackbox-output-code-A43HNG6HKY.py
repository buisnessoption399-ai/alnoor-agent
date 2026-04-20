import streamlit as st
import re
from datetime import datetime, timedelta
from typing import Dict, List, Any

class AlNoorAdmissionsAgent:
    def __init__(self):
        self.institution_info = {
            "name": "Al-Noor Tuition Center",
            "location": "Johar Town, Lahore",
            "leadership": "Principal: Mr. Ahmed Khan, M.Sc. Physics",
            "mission": "High-quality, concept-based coaching for Matric students (8th, 9th, 10th) for top BISE Lahore board results",
            "classes": ["8th", "9th", "10th"],
            "subjects": ["Mathematics", "English", "Urdu", "Physics", "Chemistry", "Biology"],
            "schedule": {
                "classes": "Monday to Friday, 4:00 PM – 7:00 PM",
                "tests": "Every Saturday",
                "office_hours": "5:00 PM – 6:00 PM (Parent meetings)"
            },
            "fees": {
                "registration": "1,500 PKR (One-time)",
                "monthly": "4,000 PKR per month",
                "discounts": "10% for siblings, 15% early bird (before Dec 15)"
            },
            "features": {
                "batch_size": "20 students max",
                "facilities": "CCTV security, AC classrooms, Monthly progress reports, PTMs"
            }
        }
        
        self.conversation_history = []
        self.user_interest_level = 0
        self.user_contact = None

    def detect_language(self, text: str) -> str:
        """Detect if message is in Urdu/Roman Urdu or English"""
        urdu_indicators = ['aap', 'bhai', 'apka', 'matric', 'lahore', 'johar', 'fee', 'class']
        text_lower = text.lower()
        if any(word in text_lower for word in urdu_indicators):
            return "urdu"
        return "english"

    def generate_response(self, user_message: str) -> str:
        """Main response generation logic"""
        user_msg_lower = user_message.lower().strip()
        lang = self.detect_language(user_message)
        
        self.conversation_history.append({"user": user_message, "timestamp": datetime.now()})
        
        # Interest tracking
        interest_keywords = ['interested', 'join', 'enroll', 'admission', 'register', 'fee', 'class', 'schedule']
        if any(keyword in user_msg_lower for keyword in interest_keywords):
            self.user_interest_level += 1
        
        # Pattern matching responses
        if any(word in user_msg_lower for word in ['hello', 'hi', 'assalam', 'salam']):
            greeting = "Assalam-o-Alaikum! 🌟 Aap kaise hain?" if lang == "urdu" else "Hello! Welcome to Al-Noor Tuition Center! 🌟 How can I help you?"
            return f"{greeting}\n\nAl-Noor Tuition Center - Johar Town, Lahore\n📚 Matric Classes (8th, 9th, 10th)\nWould you like to know about our courses, fees, or schedule?"
        
        elif any(word in user_msg_lower for word in ['fee', 'fees', 'kharcha']):
            return self._fee_response(lang)
        
        elif any(word in user_msg_lower for word in ['class', 'classes', 'course', 'subjects', 'bacha']):
            return self._classes_response(lang)
        
        elif any(word in user_msg_lower for word in ['time', 'schedule', 'timing']):
            return self._schedule_response(lang)
        
        elif any(word in user_msg_lower for word in ['discount', 'chhut']):
            return self._discount_response(lang)
        
        elif any(word in user_msg_lower for word in ['contact', 'number', 'phone', 'call']):
            return self._contact_response(lang)
        
        elif re.search(r'\d{10,}', user_message):  # Phone number detected
            self.user_contact = re.search(r'\d{10,}', user_message).group()
            return self._phone_received_response(lang)
        
        elif self.user_interest_level >= 2:
            return self._call_to_action(lang)
        
        else:
            return self._general_response(lang)
    
    def _fee_response(self, lang: str) -> str:
        fees = self.institution_info["fees"]
        if lang == "urdu":
            return f"""💰 **Fee Structure** 💰

📝 Registration Fee: {fees['registration']}
💳 Monthly Fee: {fees['monthly']}
🎁 Discounts:
- 10% siblings pe
- 15% early bird (15 Dec se pehle)

**Kya aap apne bache ke liye free demo class karwana chahte hain is hafta?** 📞"""
        else:
            return f"""💰 **Fee Structure** 💰

📝 Registration: {fees['registration']}
💳 Monthly Tuition: {fees['monthly']}
🎁 Discounts Available:
- 10% for siblings
- 15% early bird (before Dec 15)

**Would you like to schedule a FREE demo class for your child this week?** 📞"""

    def _classes_response(self, lang: str) -> str:
        info = self.institution_info
        if lang == "urdu":
            return f"""📚 **Hamare Classes** 📚

✅ 8th, 9th, 10th (Matric)
📖 Subjects: Math, English, Urdu, Science (Physics, Chem, Bio)

✨ **Special Features:**
- Past papers practice
- Weekly tests
- Personal attention (20 students max)

**Kya aapko schedule ya fees ke bare mein janna hai?**"""
        else:
            return f"""📚 **Our Classes** 📚

✅ 8th, 9th, 10th (Matric)
📖 Subjects: Math, English, Urdu, Science (Physics, Chem, Bio)

✨ **Key Features:**
- Past paper practice
- Weekly test series
- Personalized attention (20 students/batch)

**Want to know about schedule or fees?**"""

    def _schedule_response(self, lang: str) -> str:
        schedule = self.institution_info["schedule"]
        if lang == "urdu":
            return f"""⏰ **Class Schedule** ⏰

📚 Regular Classes: Mon-Fri, 4PM-7PM
📝 Tests: Har Saturday
👨‍🏫 Parents Meeting: 5PM-6PM

**Free demo class ke liye aaj hi appointment len?**"""
        else:
            return f"""⏰ **Class Schedule** ⏰

📚 Regular Classes: {schedule['classes']}
📝 Test Sessions: {schedule['tests']}
👨‍🏫 Office Hours: {schedule['office_hours']}

**Ready for a FREE demo class?**"""

    def _discount_response(self, lang: str) -> str:
        return "Main Principal se confirm karta hun is discount ke bare mein. Aap ka phone number share kar sakte hain? Hum jaldi call karenge. 📞"

    def _contact_response(self, lang: str) -> str:
        if lang == "urdu":
            return "Aap ka contact number share kar dein taake humara Principal aap se detail mein baat kar sakein. 📞"
        return "Please share your contact number so our Principal can call you for detailed discussion. 📞"

    def _phone_received_response(self, lang: str) -> str:
        if lang == "urdu":
            return f"✅ Shukriya! Aap ka number {self.user_contact} save ho gaya. Hum 1-2 ghanton mein call karenge. Koi aur sawal? 😊"
        return f"✅ Thank you! Your number {self.user_contact} is saved. We'll call you within 1-2 hours. Any other questions? 😊"

    def _call_to_action(self, lang: str) -> str:
        if lang == "urdu":
            return "🎯 **Next Step**: Kya aap apne bache ke liye **FREE demo class** is hafta schedule karna chahte hain? Bas apna contact number dein! 📞"
        return "🎯 **Next Step**: Would you like to schedule a **FREE demo class** for your child this week? Just share your contact number! 📞"

    def _general_response(self, lang: str) -> str:
        info = self.institution_info
        if lang == "urdu":
            return f"""Al-Noor Tuition Center - Johar Town, Lahore 🌟

📍 **Location**: Johar Town
👨‍🏫 **Principal**: Mr. Ahmed Khan (M.Sc. Physics)
🎯 **Focus**: 8th, 9th, 10th - BISE Top Results

**Aapko kya janna hai?**
- Classes & Subjects?
- Fee Structure?
- Schedule? 

**Free demo class available!** 😊"""
        return f"""**Al-Noor Tuition Center** - Johar Town, Lahore 🌟

📍 **Location**: Johar Town
👨‍🏫 **Principal**: Mr. Ahmed Khan, M.Sc. Physics
🎯 **Mission**: Top BISE Lahore results for 8th, 9th, 10th

**What would you like to know?**
- Classes & Subjects
- Fee Structure  
- Schedule

**FREE demo classes available!** 😊"""

def main():
    st.set_page_config(
        page_title="Al-Noor Admissions Bot",
        page_icon="🌟",
        layout="wide"
    )
    
    st.title("🌟 Al-Noor Tuition Center - Admissions Bot")
    st.markdown("**Johar Town, Lahore | Matric Coaching (8th, 9th, 10th)**")
    
    # Initialize agent
    if 'agent' not in st.session_state:
        st.session_state.agent = AlNoorAdmissionsAgent()
    
    # Chat interface
    st.subheader("💬 Chat with Admissions Officer")
    
    # Display chat history
    for msg in st.session_state.agent.conversation_history:
        with st.chat_message("user"):
            st.write(msg["user"])
        with st.chat_message("assistant"):
            st.write(msg.get("bot_response", "Processing..."))
    
    # Chat input
    if prompt := st.chat_input("Type your message here... (Apna sawal likhein)"):
        # Add user message
        with st.chat_message("user"):
            st.write(prompt)
        
        # Generate and display bot response
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                response = st.session_state.agent.generate_response(prompt)
                st.write(response)
                st.session_state.agent.conversation_history[-1]["bot_response"] = response
    
    # Sidebar with quick actions
    with st.sidebar:
        st.header("📋 Quick Info")
        st.markdown("""
        **Classes**: 8th, 9th, 10th
        **Fees**: 4,000 PKR/month
        **Registration**: 1,500 PKR
        **Location**: Johar Town, Lahore
        """)
        
        if st.button("🚀 Schedule Demo Class"):
            st.balloons()
            st.info("🎉 Demo class scheduled! We'll call you shortly.")
        
        st.markdown("---")
        st.markdown("[🌐 Visit Website](https://alnoortuition.com)")

if __name__ == "__main__":
    main()