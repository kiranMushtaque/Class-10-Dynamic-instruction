# Dynamic AI Agents for Consultation, Airline Booking, and Travel Planning

## Description
This project contains three AI-based dynamic agents that adapt their responses based on the user or traveler context. The agents demonstrate **dynamic instructions**, changing the style and content of their responses depending on input parameters.

---

## Exercises / Agents

### 1. Medical Consultation Assistant
- **Purpose:** Provide medical advice tailored to the user type.
- **Context Field:** `user_type` → `Patient`, `Medical Student`, `Doctor`
- **Behavior:**
  - **Patient:** Simple, empathetic, non-technical language.
  - **Medical Student:** Moderate medical terminology, includes learning opportunities.
  - **Doctor:** Full medical terminology, clinical, concise, and professional.

### 2. Airline Seat Preference Agent
- **Purpose:** Assist users in selecting seats based on preference and travel experience.
- **Context Fields:**  
  - `seat_preference` → `window`, `aisle`, `middle`, `any`  
  - `travel_experience` → `first_time`, `occasional`, `frequent`, `premium`  
- **Behavior Examples:**  
  - **Window + First-time:** Explain window benefits, scenic views, reassurance.  
  - **Middle + Frequent:** Acknowledge compromise, suggest strategies.  
  - **Any + Premium:** Highlight luxury options, upgrades, priority boarding.

### 3. Travel Planning Assistant
- **Purpose:** Recommend travel plans based on trip type and traveler profile.
- **Context Fields:**  
  - `trip_type` → `adventure`, `cultural`, `business`  
  - `traveler_profile` → `solo`, `family`, `executive`, `medical_student`, `doctor`  
- **Behavior Examples:**  
  - **Adventure + Solo:** Exciting activities, safety tips, social hostels, group tours.  
  - **Cultural + Family:** Kid-friendly museums, educational attractions, interactive experiences.  
  - **Business + Executive:** Efficient travel, airport proximity, premium lounges, reliable Wi-Fi.  
  - **Medical Student / Doctor:** Learning opportunities, workshops, local experiences, networking.

---

## Usage
1. Run each agent in a terminal.  
2. Provide context parameters (like `user_type`, `seat_preference`, `trip_type`, etc.).  
3. Ask a question, and the AI agent will respond dynamically based on your input.

---

## Project Notes
- Built using Python, `agents` framework, `pydantic` for context modeling, and `asyncio` for asynchronous calls.  
- Designed to demonstrate **dynamic AI instructions / context-aware responses**.  
- Project uses a **virtual environment** to manage dependencies.
