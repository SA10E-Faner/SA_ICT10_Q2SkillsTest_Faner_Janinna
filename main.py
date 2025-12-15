from pyscript import document

club_info = {
    "chess": {
        "name": "Chess Club",
        "crest": "♟️👑",
        "description": "A club for chess enthusiasts of all skill levels.",
        "meeting_time": "Every Wednesday 3:30–5:00 PM",
        "location": "Room 405",
        "advisor": "Mr. Prewett",
        "members": 20,
        "category": "Academic",
        "requirements": [
            "Interest in chess strategy",
            "Patience and focus",
            "Willingness to practice regularly"
        ]
    },
    "drama": {
        "name": "Drama Club",
        "crest": "🎭🌹",
        "description": "For students interested in theater, acting, and stage production.",
        "meeting_time": "Every Monday & Thursday 4:00–6:00 PM",
        "location": "Theater",
        "advisor": "Ms. Sowell",
        "members": 22,
        "category": "Arts",
        "requirements": [
            "Audition participation",
            "Confidence on stage",
            "Commitment to rehearsals"
        ]
    },
    "robotics": {
        "name": "Robotics Club",
        "crest": "🤖⚙️",
        "description": "Design, build, and program robots for competitions.",
        "meeting_time": "Every Tuesday 3:45–5:30 PM",
        "location": "Computer Lab",
        "advisor": "Ms. Devin",
        "members": 18,
        "category": "Academic",
        "requirements": [
            "Interest in robotics and technology",
            "Basic coding curiosity",
            "Teamwork skills"
        ]
    },
    "debate": {
        "name": "Debate Club",
        "crest": "🗣️📜",
        "description": "Develop public speaking and argumentation skills.",
        "meeting_time": "Every Friday 3:30–5:00 PM",
        "location": "Room 507",
        "advisor": "Ms. Sallow",
        "members": 12,
        "category": "Academic",
        "requirements": [
            "Public speaking confidence",
            "Critical thinking",
            "Respectful discussion"
        ]
    },
    "art": {
        "name": "Art Club",
        "crest": "🎨🎀",
        "description": "Explore various art mediums and techniques.",
        "meeting_time": "Every Wednesday 3:45–5:15 PM",
        "location": "Art Gallery",
        "advisor": "Mr. Cecil",
        "members": 20,
        "category": "Arts",
        "requirements": [
            "Creativity and imagination",
            "Sketchbook or art materials",
            "Love for artistic expression"
        ]
    }
}


def show_club_info(e):
    selected = document.getElementById("club-select").value
    info = club_info.get(selected)

    if not info:
        document.getElementById("club-info").innerHTML = ""
        return

    if info["category"] == "Academic":
        badge = '<span class="badge badge-academic">💎 Royal Scholar Club</span>'
    else:
        badge = '<span class="badge badge-arts">🎀 Creative Charm Club</span>'

    requirements_html = "".join(
        f"<li>{req}</li>" for req in info["requirements"]
    )

    output = f"""
    <div class="crest">{info['crest']}</div>
    <div class="club-title">👑 {info['name']} 👑</div>
    {badge}<br><br>

    ✨ <b>Description:</b> {info['description']}<br>
    ⏰ <b>Meeting Time:</b> {info['meeting_time']}<br>
    📍 <b>Location:</b> {info['location']}<br>
    👩‍🏫 <b>Advisor:</b> {info['advisor']}<br>
    👸 <b>Members:</b> {info['members']}<br><br>

    🎒 <b>Requirements:</b>
    <ul>
        {requirements_html}
    </ul>

    """

    document.getElementById("club-info").innerHTML = output
