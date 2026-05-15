from app import db

# Association table for many-to-many relationship
incident_tags = db.Table(
    'incident_tags',

    db.Column(
        'incident_id',
        db.Integer,
        db.ForeignKey('incident.id')
    ),

    db.Column(
        'tag_id',
        db.Integer,
        db.ForeignKey('tag.id')
    )
)


class Incident(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    title = db.Column(db.String(200), nullable=False)

    location = db.Column(db.String(200))

    description = db.Column(db.Text)

    annotations = db.relationship(
        'Annotation',
        backref='incident',
        lazy=True
    )

    # MANY TO MANY TAG RELATIONSHIP
    tags = db.relationship(
        'Tag',
        secondary=incident_tags,
        backref=db.backref('incidents', lazy=True)
    )

    def to_dict(self):

        return {
            "id": self.id,
            "title": self.title,
            "location": self.location,
            "description": self.description,

            # Include tags in JSON
            "tags": [tag.name for tag in self.tags]
        }


class Annotation(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    incident_id = db.Column(
        db.Integer,
        db.ForeignKey('incident.id'),
        nullable=False
    )

    note = db.Column(db.Text, nullable=False)

    def to_dict(self):

        return {
            "id": self.id,
            "incident_id": self.incident_id,
            "note": self.note
        }


class Tag(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(
        db.String(100),
        unique=True,
        nullable=False
    )

    def to_dict(self):

        return {
            "id": self.id,
            "name": self.name
        }
