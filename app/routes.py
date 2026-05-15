from flask import Blueprint, jsonify, request, render_template

from app.models import (
    Incident,
    Annotation,
    Tag
)

from app import db

main = Blueprint('main', __name__)


@main.route('/')
def home():
    return render_template('index.html')


# GET all incidents
@main.route('/incidents', methods=['GET'])
def get_incidents():

    incidents = Incident.query.all()

    return jsonify([
        incident.to_dict()
        for incident in incidents
    ])


# POST new incident
@main.route('/incidents', methods=['POST'])
def add_incident():

    data = request.get_json()

    incident = Incident(
        title=data['title'],
        location=data.get('location'),
        description=data.get('description')
    )

    # Add tags if provided
    tag_names = data.get('tags', [])

    for name in tag_names:

        tag = Tag.query.filter_by(name=name).first()

        if not tag:
            tag = Tag(name=name)

        incident.tags.append(tag)

    db.session.add(incident)
    db.session.commit()

    return jsonify({
        "message": "Incident added successfully"
    })


# POST annotation
@main.route('/annotations', methods=['POST'])
def add_annotation():

    data = request.get_json()

    annotation = Annotation(
        incident_id=data['incident_id'],
        note=data['note']
    )

    db.session.add(annotation)
    db.session.commit()

    return jsonify({
        "message": "Annotation added successfully"
    })


# SEARCH incidents by title, description, or tags
@main.route('/search', methods=['GET'])
def search_incidents():

    query = request.args.get('q')

    results = Incident.query.join(Incident.tags).filter(
        db.or_(
            Incident.title.ilike(f'%{query}%'),
            Incident.description.ilike(f'%{query}%'),
            Tag.name.ilike(f'%{query}%')
        )
    ).distinct().all()

    return jsonify([
        incident.to_dict()
        for incident in results
    ])


# FILTER by location
@main.route('/filter/location', methods=['GET'])
def filter_location():

    location = request.args.get('location')

    results = Incident.query.filter_by(
        location=location
    ).all()

    return jsonify([
        incident.to_dict()
        for incident in results
    ])
