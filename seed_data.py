from app import create_app, db
from app.models import Incident, Tag

app = create_app()

with app.app_context():

    incidents = [

        {
            "title": "Chatsworth Collision",
            "location": "California",
            "description":
                "2008 commuter rail collision caused by operator distraction and absence of Positive Train Control.",
            "tags": ["PTC", "human factors", "signal failure"]
        },

        {
            "title": "Ladbroke Grove Crash",
            "location": "United Kingdom",
            "description":
                "1999 rail crash linked to signal visibility issues and driver response failure.",
            "tags": ["signal failure", "human factors"]
        },

        {
            "title": "Clapham Junction Crash",
            "location": "United Kingdom",
            "description":
                "1988 collision caused by faulty railway signaling wiring.",
            "tags": ["signaling", "infrastructure"]
        },

        {
            "title": "Amagasaki Derailment",
            "location": "Japan",
            "description":
                "2005 derailment associated with excessive speed and operator pressure.",
            "tags": ["human factors", "overspeed"]
        },

        {
            "title": "Philadelphia Derailment",
            "location": "Pennsylvania",
            "description":
                "2015 derailment caused by excessive speed entering a curve.",
            "tags": ["speed control", "PTC"]
        }

    ]

    for item in incidents:

        incident = Incident(
            title=item["title"],
            location=item["location"],
            description=item["description"]
        )

        for tag_name in item["tags"]:

            tag = Tag.query.filter_by(
                name=tag_name
            ).first()

            if not tag:
                tag = Tag(name=tag_name)

            incident.tags.append(tag)

        db.session.add(incident)

    db.session.commit()

    print("Database seeded successfully.")
