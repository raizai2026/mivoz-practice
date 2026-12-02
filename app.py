
import streamlit as st
from pathlib import Path
from openai import OpenAI

# ==================================================
# 1. PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="MiVoz Practice | My Voice, My Progress",
    page_icon="🌺",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ==================================================
# 2. COLORFUL DESIGN
# ==================================================

st.markdown("""<style> /* Main background */ .stApp { background-color: #F4FAFF; } /* Main headings */ h1, h2, h3 { color: #244A73; } /* Welcome banner */ .welcome-banner { background: linear-gradient( 120deg, #7ED6DF, #A8E6CF, #FFEAA7 ); padding: 45px 30px; border-radius: 25px; text-align: center; margin-bottom: 25px; } .welcome-title { font-size: 65px; font-weight: 800; color: #244A73; margin-bottom: 5px; } .welcome-subtitle { font-size: 25px; color: #345B75; } .welcome-message { font-size: 19px; color: #345B75; margin-top: 20px; } /* Feature cards */ .feature-card { background-color: white; padding: 25px; border-radius: 20px; text-align: center; min-height: 180px; border: 2px solid #E2EDF5; box-shadow: 0px 4px 12px rgba(0,0,0,0.05); } .feature-title { font-size: 24px; font-weight: bold; color: #244A73; } .feature-text { font-size: 16px; color: #536777; } /* Activity cards */ .activity-card { background-color: white; padding: 25px; border-radius: 20px; min-height: 220px; border: 2px solid #DCEBF4; box-shadow: 0px 4px 12px rgba(0,0,0,0.05); } .activity-title { font-size: 21px; font-weight: bold; color: #244A73; } .activity-text { font-size: 16px; color: #536777; } .ready-label { color: #169B62; font-weight: bold; } .soon-label { color: #D18A13; font-weight: bold; } /* Buttons */ div.stButton > button { border-radius: 15px; font-weight: bold; min-height: 50px; } /* Footer */ .footer { text-align: center; color: #718096; padding-top: 20px; } </style>""", unsafe_allow_html=True)


# Practice mode: no login or database.
st.info("Practice Edition | No login required. Do not enter names or personal information. Writing is sent to the AI provider for feedback and is not saved in a MiVoz database.")

def practice_client():
    import os
    key = os.environ.get("OPENAI_API_KEY")
    if not key:
        try:
            key = st.secrets["OPENAI_API_KEY"]
        except Exception:
            raise RuntimeError("Teacher must configure the API key.") from None
    count = st.session_state.get("practice_requests", 0)
    if count >= 12:
        raise RuntimeError("Practice session feedback limit reached.")
    st.session_state.practice_requests = count + 1
    return OpenAI(api_key=key, timeout=30, max_retries=0)

# ==================================================
# 3. AI FEEDBACK FUNCTION
# ==================================================

def get_ai_feedback(questions):

    client = practice_client()

    student_writing = "\n".join(
        f"Question {i}: {question}"
        for i, question in enumerate(questions, start=1)
    )

    response = client.responses.create(
        model="gpt-4.1-mini",
                        store=False,
                        max_output_tokens=1500,

        instructions="""
        You are MiVoz, a supportive English writing tutor
        for middle and high school English learners.

        Students listened to a principal's announcement
        about a gardening expert named Ms. Garcia.

        They wrote three questions they would like
        to ask her.

        Evaluate EACH question separately.

        IMPORTANT RULES:

        1. Check question formation, grammar,
           punctuation, and clarity.

        2. Identify only genuine errors.

        3. Explain what the student did well.

        4. Identify ONE specific improvement
           only when an error exists.

        5. Give a revision challenge.

        6. NEVER provide the corrected sentence.

        7. NEVER rewrite the student's question.

        8. If a question is correct, clearly state:
           "Your question is correct. No revision needed."

        9. Provide feedback in BOTH English and Spanish.

        10. Use simple, encouraging language.

        11. Do not suggest Spanish punctuation
            conventions for English questions.

        12. Do not assign official AZELLA scores.

        Use this format:

        ## QUESTION 1

        ### ENGLISH
        **What You Did Well:**
        **What You Can Improve:**
        **Your Revision Challenge:**

        ### ESPAÑOL
        **Lo que hiciste bien:**
        **Lo que puedes mejorar:**
        **Tu desafío:**

        Repeat for Questions 2 and 3.
        """,

        input=student_writing
    )

    return response.output_text


# ==================================================
# 4. SESSION STATE
# ==================================================

if "page" not in st.session_state:
    st.session_state.page = "home"

if "submitted_questions" not in st.session_state:
    st.session_state.submitted_questions = None

if "ai_feedback" not in st.session_state:
    st.session_state.ai_feedback = None


# ==================================================

if "story_original" not in st.session_state:
    st.session_state.story_original = None

if "story_feedback" not in st.session_state:
    st.session_state.story_feedback = None

if "story_revised" not in st.session_state:
    st.session_state.story_revised = None


# 5. NAVIGATION FUNCTIONS
# ==================================================

def go_home():
    st.session_state.page = "home"


def start_activity():
    st.session_state.page = "activity1"


# ==================================================

def start_activity2():
    st.session_state.page = "activity2"


def start_activity3():
    st.session_state.page = "activity3"


# 6. LANDING PAGE
# ==================================================

if st.session_state.page == "home":


    # ==========================================
    # MIVOZ LOGO
    # ==========================================

    logo_path = Path(__file__).parent / "mivoz_logo.png"

    if logo_path.exists():

        left_space, logo_column, right_space = st.columns(
            [1, 4, 1]
        )

        with logo_column:
            st.image(
                str(logo_path),
                use_container_width=True
            )

    else:
        st.title("MiVoz")
        st.subheader("My Voice, My Progress")

    st.markdown("""
<div style="background-color:#E6F7F5;
            padding:25px;
            border-radius:20px;
            text-align:center;
            font-size:19px;
            color:#244A73;">
<b>Every word matters. Every voice grows.</b><br><br>
Welcome to your English writing journey!
Practice your writing, receive helpful feedback,
and become a more confident writer.
</div>
""", unsafe_allow_html=True)

    st.write("")

    # ------------------------------------------
    # HOW MIVOZ WORKS
    # ------------------------------------------

    st.header("✨ How MiVoz Works")

    col1, col2, col3 = st.columns(3, gap="large")

    with col1:
        st.markdown("""<div class="feature-card"> <div class="feature-title">✍️ WRITE</div> <p class="feature-text"> Express your ideas through fun writing activities! </p> </div>""", unsafe_allow_html=True)

    with col2:
        st.markdown("""<div class="feature-card"> <div class="feature-title">🤖 LEARN</div> <p class="feature-text"> Receive personalized AI feedback in English and Spanish. </p> </div>""", unsafe_allow_html=True)

    with col3:
        st.markdown("""<div class="feature-card"> <div class="feature-title">🌟 IMPROVE</div> <p class="feature-text"> Revise your writing and celebrate your progress! </p> </div>""", unsafe_allow_html=True)

    st.write("")
    st.write("")

    # ------------------------------------------
    # WRITING ACTIVITIES
    # ------------------------------------------

    st.header("📚 Choose Your Writing Adventure")

    activity1, activity2, activity3 = st.columns(
        3,
        gap="large"
    )

    with activity1:

        st.markdown("""<div class="activity-card"> <div class="activity-title"> 🌱 Activity 1 </div> <h4>Look, Listen, and Ask</h4> <p class="activity-text"> Explore a school garden, listen to an announcement, and write three questions. </p> <p class="ready-label"> ● READY TO EXPLORE! </p> </div>""", unsafe_allow_html=True)

        st.button(
            "🚀 Start Activity 1",
            use_container_width=True,
            type="primary",
            on_click=start_activity
        )

    with activity2:

        st.markdown("""<div class="activity-card"> <div class="activity-title"> 🎒 Activity 2 </div> <h4>Picture Story</h4> <p class="activity-text"> Look at four pictures and write a paragraph telling a complete story. </p> <p class="ready-label"> ● READY TO EXPLORE! </p> </div>""", unsafe_allow_html=True)

        st.button(
            "🚀 Start Activity 2",
            key="activity2_button",
            use_container_width=True,
            on_click=start_activity2
        )

    with activity3:
        st.markdown(
            """<div class="activity-card">
            <div class="activity-title">🗺️ Activity 3</div>
            <h4>Find Your Way!</h4>
            <p class="activity-text">
            Explore a town map, listen to directions, and
            write clear instructions using directional
            vocabulary and transitional phrases.
            </p>
            <p class="ready-label">● READY TO EXPLORE!</p>
            </div>""",
            unsafe_allow_html=True
        )

        st.button(
            "🚀 Start Activity 3",
            key="activity3_button",
            use_container_width=True,
            on_click=start_activity3
        )

# ==================================================
# 7. WRITING ACTIVITY 1
# ==================================================

elif st.session_state.page == "activity1":

    st.button(
        "🏠 Back to Home",
        on_click=go_home
    )

    st.title("🌱 MiVoz Writing Adventure")

    st.subheader(
        "Activity 1: Look, Listen, and Ask"
    )

    st.write(
        "Look carefully at the picture and listen "
        "to the principal's announcement."
    )

    st.info(
        "Your Task: Write THREE questions you would "
        "like to ask Ms. Garcia, the gardening expert. "
        "Use complete sentences and question marks."
    )

    # ------------------------------------------
    # PICTURE AND AUDIO
    # ------------------------------------------

    left_column, right_column = st.columns(
        [1.2, 1],
        gap="large"
    )

    with left_column:

        st.subheader("🌱 School Garden")

        image_path = (
            Path(__file__).parent /
            "writing_picture.png"
        )

        if image_path.exists():

            st.image(
                str(image_path),
                caption="Students Working in a School Garden",
                use_container_width=True
            )

        else:
            st.warning(
                "School garden picture not found."
            )

        st.subheader("🔊 Principal's Announcement")

        audio_path = (
            Path(__file__).parent /
            "garden_announcement.mp3"
        )

        if audio_path.exists():

            st.audio(
                str(audio_path),
                format="audio/mpeg"
            )

        else:
            st.warning(
                "Audio announcement not found."
            )

    # ------------------------------------------
    # STUDENT WRITING
    # ------------------------------------------

    with right_column:

        st.subheader("📝 Your Questions")

        st.write(
            "Write one complete question in each box."
        )

        question1 = st.text_area(
            "Question 1",
            placeholder="Type your first question...",
            height=100,
            key="question1"
        )

        question2 = st.text_area(
            "Question 2",
            placeholder="Type your second question...",
            height=100,
            key="question2"
        )

        question3 = st.text_area(
            "Question 3",
            placeholder="Type your third question...",
            height=100,
            key="question3"
        )

        if st.button(
            "Submit My Questions",
            type="primary",
            use_container_width=True
        ):

            questions = [
                question1,
                question2,
                question3
            ]

            if not all(
                question.strip()
                for question in questions
            ):

                st.warning(
                    "Please complete all three questions "
                    "before submitting."
                )

            else:

                st.session_state.submitted_questions = (
                    questions.copy()
                )

                st.session_state.ai_feedback = None

                st.success(
                    "Great work! Your questions "
                    "have been submitted."
                )

    # ------------------------------------------
    # AI FEEDBACK
    # ------------------------------------------

    if st.session_state.submitted_questions is not None:

        st.divider()

        st.subheader("📝 Your Submitted Questions")

        for number, question in enumerate(
            st.session_state.submitted_questions,
            start=1
        ):

            st.write(
                f"**Question {number}:** {question}"
            )

        st.divider()

        st.subheader("🤖 MiVoz AI Writing Feedback")

        st.write(
            "Click below to receive personalized "
            "feedback in English and Spanish."
        )

        if st.button(
            "🤖 Get AI Feedback",
            use_container_width=True
        ):

            try:

                with st.spinner(
                    "MiVoz is reviewing your writing..."
                ):

                    feedback = get_ai_feedback(
                        st.session_state.submitted_questions
                    )

                    st.session_state.ai_feedback = (
                        feedback
                    )

            except Exception as e:

                st.caption(type(e).__name__)
                st.error(
                    "Unable to generate AI feedback. "
                    "Please check your API connection."
                )

        if st.session_state.ai_feedback is not None:

            st.success(
                "🌟 Your personalized feedback is ready!"
            )

            st.markdown(
                st.session_state.ai_feedback
            )

            st.info(
                "✏️ Read your feedback carefully. "
                "Revise your questions above "
                "and submit again!"
            )




# ==========================================================
# MIVOZ_ACTIVITY2_INSTALLED
# ACTIVITY 2: PICTURE STORY
# ==========================================================

elif st.session_state.page == "activity2":

    st.button(
        "🏠 Back to Home",
        on_click=go_home
    )

    st.title("🎒 MiVoz Writing Adventure")
    st.subheader("Activity 2: Picture Story")

    st.write(
        "Look carefully at the four pictures. "
        "Listen to the instructions and write a paragraph "
        "telling the complete story."
    )

    # PICTURE
    st.subheader("👀 Look at the Pictures")

    picture_path = Path(__file__).parent / "picture_story_1.png"

    left_space, picture_column, right_space = st.columns(
        [1, 3, 1]
    )

    with picture_column:
        st.image(
            str(picture_path),
            use_container_width=True
        )

    # AUDIO
    st.subheader("🔊 Listen to the Instructions")

    audio_path = Path(__file__).parent / "picture_story_audio.mp3"

    st.audio(
        str(audio_path),
        format="audio/mpeg",
        autoplay=False
    )

    # WORD BANK
    st.subheader("📖 Word Bank")

    st.markdown("""
    **backpack**

    **bench**

    **found**

    **teacher**

    **returned**
    """)

    # WRITING INSTRUCTIONS
    st.subheader("✏️ Writing Instructions")

    st.write(
        "Write one paragraph telling the story "
        "from beginning to end using your own words."
    )

    st.markdown("""
    **Check Your Work**

    - Tell a complete story from beginning to end.
    - Organize your ideas in a logical order.
    - Use complete sentences.
    - Check your grammar, spelling, and punctuation.
    """)

    st.divider()

    # STUDENT WRITING
    st.subheader("📝 Write Your Story")

    story = st.text_area(
        "Write your paragraph here:",
        height=200,
        key="story_input",
        placeholder="Write your story here..."
    )

    if st.button(
        "📤 Submit My Story",
        type="primary"
    ):

        if not story.strip():
            st.warning("Please write your story before submitting.")

        else:
            st.session_state.story_original = story
            st.session_state.story_feedback = None
            st.session_state.story_revised = None

            st.success("Your story has been submitted!")

    # AI FEEDBACK
    if st.session_state.story_original:

        st.divider()

        st.subheader("🤖 Learn From Your Writing")

        st.write(
            "Click below to receive personalized feedback "
            "in English and Spanish."
        )

        if st.button("✨ Get AI Feedback"):

            with st.spinner("MiVoz is reviewing your story..."):

                try:
                    from openai import OpenAI

                    client = practice_client()

                    response = client.responses.create(
                        model="gpt-4.1-mini",
                        store=False,
                        max_output_tokens=1500,

                        instructions="""
You are MiVoz, a supportive bilingual English writing
tutor for English learners.

The student is completing a four-picture writing activity.

PICTURE CONTEXT:
1. A boy leaves a backpack on a bench.
2. A girl finds the backpack.
3. The girl brings it to a teacher.
4. The backpack is returned to the boy.

IMPORTANT:
The picture descriptions are background information.
They are NOT the student's writing.

Evaluate ONLY what the student actually wrote.

FIRST, determine the type of student response.

CATEGORY 1: NON-ATTEMPT OR UNRELATED RESPONSE

Examples:
- "I don't know"
- "asdfghjkl"
- "blah blah"
- Random letters
- Unrelated words or sentences

Accept the response.

Do not criticize, shame, or penalize the student.

Do not invent writing strengths.

Do not evaluate grammar, organization, or sequencing.

Provide brief, encouraging feedback.

Ask ONE simple question about the pictures
to help the student begin writing.

Encourage the student to try writing one sentence.

Do not provide the answer.

CATEGORY 2: SINGLE WORD OR WORD COMBINATION

Examples:
- "backpack"
- "boy backpack"
- "girl found backpack"

If the words relate to the pictures,
recognize the relevant vocabulary or idea.

Encourage the student to expand the response
into a complete sentence.

Do not treat grammatical errors as evidence
that the student has not attempted the task.

Do not invent additional details.

CATEGORY 3: SHORT MEANINGFUL SENTENCE

Examples:
- "The boy lost his backpack."
- "A girl found the bag."

Recognize the actual idea expressed.

Encourage the student to add another event
or explain what happened next.

Only mention genuine writing errors.

CATEGORY 4: DEVELOPING OR COMPLETE STORY

The student attempts to describe multiple events
or tell a story based on the pictures.

Evaluate:
- Organization and sequencing
- Grammar and verb tense
- Sentence structure
- Vocabulary
- Relevant details

Identify strengths supported by the student's writing.

Provide no more than THREE specific suggestions
for improvement.

Do not invent strengths or weaknesses.

GENERAL FEEDBACK RULES:

Always provide feedback in ENGLISH first,
followed by SPANISH.

Use clear, encouraging, age-appropriate language.

Do not assign scores.

Do not claim that the student described an event
unless the student actually wrote about that event.

Do not rewrite the student's response.

Do not provide corrected sentences.

Do not write the picture story for the student.

Encourage independent writing and revision.

Keep feedback concise, especially for
students who are just beginning to write.
""",

                        input=st.session_state.story_original
                    )

                    st.session_state.story_feedback = (
                        response.output_text
                    )

                except Exception as e:
                    st.error(
                        "Unable to generate AI feedback. "
                        "Please check your API connection."
                    )
                    st.caption(type(e).__name__)

        # DISPLAY FEEDBACK
        if st.session_state.story_feedback:

            st.success("Your personalized feedback is ready!")

            st.markdown(st.session_state.story_feedback)

            st.divider()

            # REVISION
            st.subheader("🌟 Improve Your Story!")

            st.write(
                "Read your feedback carefully. "
                "Revise your paragraph using your own words."
            )

            revised_story = st.text_area(
                "Write your improved story:",
                height=200,
                key="story_revision_input"
            )

            if st.button("✅ Submit My Revision"):

                if not revised_story.strip():
                    st.warning("Please write your revised story.")

                else:
                    st.session_state.story_revised = revised_story

                    st.success(
                        "Great work! Your revision is complete."
                    )

            # COMPARISON
            if st.session_state.story_revised:

                st.divider()

                st.subheader("📊 See Your Writing Progress")

                original_col, revised_col = st.columns(2)

                with original_col:
                    st.markdown("### 📝 Original Story")
                    st.info(st.session_state.story_original)

                with revised_col:
                    st.markdown("### 🌟 Revised Story")
                    st.success(st.session_state.story_revised)

                st.balloons()


# ==================================================

# ============================================
# ACTIVITY 3 — FIND YOUR WAY!
# ============================================

elif st.session_state.page == "activity3":

    st.title("🗺️ Activity 3: Find Your Way!")

    st.markdown(
        "Listen to the directions and use the town map "
        "to explain how to reach different destinations."
    )

    st.divider()

    # Teacher assignment
    st.subheader("📋 Your Teacher's Assignment")

    assigned_prompts = st.radio(
        "How many prompts did your teacher assign?",
        options=[1, 2, 3],
        format_func=lambda n: (
            f"{n} Prompt" if n == 1 else f"{n} Prompts"
        ),
        horizontal=True,
        key="activity3_assigned_prompts"
    )

    st.info(
        f"Complete {assigned_prompts} "
        f"{'prompt' if assigned_prompts == 1 else 'prompts'} "
        "before continuing."
    )

    st.divider()

    # Town map
    st.subheader("🏘️ Explore the Town Map")

    map_left, map_center, map_right = st.columns(
        [1, 4, 1]
    )

    with map_center:
        st.image(
            "mivoz_town_map.png",
            caption="MiVoz Town Map — Find Your Way!",
            use_container_width=True
        )

    st.markdown(
        "**Tip:** Look carefully at the streets, "
        "buildings, and compass before writing."
    )

    st.divider()

    # ============================================
    # ACTIVITY 3 — LISTENING AND WRITING PROMPTS
    # ============================================

    prompts = [
        {
            "title": "Prompt 1 — Going to the Library",
            "audio": "activity3_prompt1.mp3",
            "start": "School",
            "destination": "Library"
        },
        {
            "title": "Prompt 2 — Going to the Hospital",
            "audio": "activity3_prompt2.mp3",
            "start": "Maria's House",
            "destination": "Hospital"
        },
        {
            "title": "Prompt 3 — Going to the Grocery Store",
            "audio": "activity3_prompt3.mp3",
            "start": "Restaurant",
            "destination": "Grocery Store"
        }
    ]

    st.subheader("🎧 Listen and Write")

    st.write(
        "Listen to each assigned prompt. Study the map "
        "and write a paragraph explaining the directions."
    )

    st.info(
        "You may use left/right, north/south/east/west, "
        "or both. Remember to use transitional phrases "
        "and complete sentences."
    )

    for i, prompt in enumerate(prompts[:assigned_prompts]):

        st.divider()

        st.markdown(f"### {prompt['title']}")

        st.audio(prompt["audio"])

        st.markdown(
            f"**Starting Point:** {prompt['start']}  "
            f"<br>**Destination:** {prompt['destination']}",
            unsafe_allow_html=True
        )


        response_key = f"activity3_response_{i+1}"
        original_key = f"activity3_original_{i+1}"
        submitted_key = f"activity3_submitted_{i+1}"
        revision_key = f"activity3_revision_{i+1}"
        feedback_key = f"activity3_feedback_{i+1}"
        checked_key = f"activity3_last_checked_{i+1}"

        student_response = st.text_area(
            "Write your directions in a paragraph:",
            height=180,
            key=response_key,
            placeholder=(
                "First, ... Next, ... Then, ... Finally, ..."
            )
        )

        if st.button(
            "📤 Submit My Writing",
            key=f"activity3_submit_{i+1}",
            use_container_width=True
        ):
            writing = student_response.strip()

            if not writing:
                st.warning(
                    "Please write your directions before submitting."
                )
            elif not any(c.isalpha() for c in writing):
                st.warning(
                    "Please enter meaningful written directions."
                )
            else:
                if original_key not in st.session_state:
                    st.session_state[original_key] = writing

                st.session_state[submitted_key] = writing

                if writing != st.session_state[original_key]:
                    st.session_state[revision_key] = writing

                # Old feedback must not apply to a new submission.
                if st.session_state.get(checked_key) != writing:
                    st.session_state.pop(feedback_key, None)

                st.success("Your writing has been submitted!")

        submitted_text = st.session_state.get(submitted_key)

        if submitted_text:
            if student_response.strip() != submitted_text:
                st.warning(
                    "You have unsaved changes. Click "
                    "'Submit My Writing' to submit this version."
                )
            else:
                st.info(
                    "Your paragraph is submitted. "
                    "You can now request AI writing feedback."
                )

            if st.button(
                "🤖 Get AI Writing Feedback",
                key=f"activity3_feedback_button_{i+1}",
                use_container_width=True,
                disabled=(
                    student_response.strip() != submitted_text
                )
            ):
                with st.spinner(
                    "MiVoz is checking your route and writing..."
                ):
                    try:
                        from openai import OpenAI

                        client = practice_client()

                        town_map = """
MiVoz Town Map

Compass:
North = up
South = down
East = right
West = left

Buildings arranged in three rows:

NORTH ROW (west to east):
Library | Grocery Store | Park

MIDDLE ROW (west to east):
School | Post Office | Hospital

SOUTH ROW (west to east):
Restaurant | Bank | Maria's House

Horizontal streets:
Maple Street separates the north and middle rows.
Oak Street separates the middle and south rows.
Pine Street runs along the southern edge.

Vertical streets:
1st Avenue separates the west and center columns.
2nd Avenue separates the center and east columns.

Important:
These are building positions and street labels.
They do not fully specify entrances, intersections,
turn restrictions, or all possible walking paths.
Do not invent these details.

Students may describe different valid routes.
"""

                        instructions = """
You are MiVoz, a supportive English writing
tutor for English language learners.

Your task is to assess BOTH:
A. Whether the student's directions are
   geographically consistent with the town map.
B. The quality of the student's English writing.

FIRST — RESPONSE RELEVANCE

Determine whether the response is a meaningful
attempt to give directions.

Flag random letters, gibberish, repeated
unrelated words, or irrelevant writing.

Do not penalize beginner English, short but
meaningful directions, spelling mistakes,
or imperfect grammar.

If the response is meaningless, explain kindly
that it does not answer the prompt. Ask for
meaningful directions. Do not give normal
writing feedback.

SECOND — ROUTE ACCURACY

Use exactly one of these labels:

ROUTE ACCURACY: ACCURATE ROUTE
Use only when the stated movements clearly
and consistently reach the correct destination.

ROUTE ACCURACY: INCORRECT ROUTE
Use when the directions clearly move toward
the wrong location, contradict the map,
or end at the wrong destination.

ROUTE ACCURACY: ROUTE NEEDS CLARIFICATION
Use when directions are too vague, incomplete,
or ambiguous to determine whether they work.

Be cautious:
- Do not assume that mentioning the correct
  destination proves the route is accurate.
- Trace stated movements using the compass
  and relative building positions.
- Check whether the student begins at the
  assigned starting point.
- Check whether movements are consistent
  with the destination's relative location.
- Do not invent intersections, road access,
  building entrances, or other map details.
- When the map does not provide enough
  information, choose NEEDS CLARIFICATION.
- Accept alternative routes when supported.
- Accept left/right, cardinal directions,
  or a combination.
- For left/right, consider the traveler's
  current facing direction.
- Never require compass terminology.

If incorrect, explicitly state:
"Your directions do not lead to the correct
destination based on the town map."

Then identify ONE specific problem and give
a hint that helps the student reconsider it.

Do not provide the complete corrected route.

THIRD — ENGLISH WRITING FEEDBACK

Evaluate separately:

1. Transitional phrases
2. Directional vocabulary
3. Grammar and sentence structure
4. Organization and clarity

Use these exact feedback headings:

### Route Accuracy
State one of the three labels and briefly
explain the reasoning.

### What You Did Well
Identify specific writing strengths.

### What You Can Improve
Identify route or language issues.

### Suggestions for Revision
Provide 1 to 3 actionable hints.
Do not give a complete model paragraph.

### Spanish Support
Provide a brief Spanish explanation only
when it would help the student understand
an important correction.

Be encouraging, concise, and specific.
Do not give a numerical score.
Do not claim certainty when the map or
student's wording is ambiguous.
"""

                        student_input = f"""
{town_map}

ASSIGNED TASK:
{prompt['title']}

Starting point: {prompt['start']}
Destination: {prompt['destination']}

STUDENT'S SUBMITTED PARAGRAPH:
{submitted_text}
"""

                        ai_response = client.responses.create(
                            model="gpt-4.1-mini",
                        store=False,
                        max_output_tokens=1500,
                            instructions=instructions,
                            input=student_input
                        )

                        st.session_state[feedback_key] = (
                            ai_response.output_text
                        )
                        st.session_state[checked_key] = (
                            submitted_text
                        )

                    except Exception as e:
                        st.error(
                            "AI feedback is temporarily unavailable."
                        )
                        st.caption(type(e).__name__)

        if (
            st.session_state.get(feedback_key)
            and st.session_state.get(checked_key)
            == st.session_state.get(submitted_key)
        ):
            st.success("Your AI feedback is ready!")
            st.markdown(st.session_state[feedback_key])

            st.info(
                "Read the feedback. Revise your paragraph "
                "in the writing box, then click "
                "'Submit My Writing' again."
            )

        if st.session_state.get(revision_key):
            st.success(
                "A revised version has been submitted."
            )

    st.divider()
    st.subheader("✅ Activity 3 Progress")

    completed = sum(
        bool(st.session_state.get(
            f"activity3_submitted_{j+1}"
        ))
        for j in range(assigned_prompts)
    )

    st.progress(completed / assigned_prompts)

    st.write(
        f"{completed} of {assigned_prompts} "
        "assigned prompts submitted."
    )

    if completed == assigned_prompts:
        st.success(
            "You have submitted all your assigned prompts!"
        )

        if st.button(
            "🏁 Finish Activity 3",
            key="activity3_finish",
            use_container_width=True
        ):
            st.session_state["activity3_finished"] = True

    if st.session_state.get("activity3_finished"):
        if completed == assigned_prompts:
            st.success(
                "Activity 3 complete! Great work!"
            )
        else:
            st.session_state["activity3_finished"] = False

    st.button(
        "⬅️ Back to Home",
        on_click=go_home,
        use_container_width=True,
        key="activity3_home"
    )

# 8. FOOTER
# ==================================================

st.divider()

st.markdown("""<div class="footer"> 🌈 MiVoz | My Voice, My Progress <br> Every word matters. Every voice grows. </div>""", unsafe_allow_html=True)
