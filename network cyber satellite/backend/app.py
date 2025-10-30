from flask import Flask, request, jsonify
from extensions import db  # Import db from extensions

def create_app():
    app = Flask(__name__)
    app.config['SQLALCHEMY_DATABASE_URI'] = "postgresql://postgres:chandkumari@localhost:5432/satellite_cybersec"
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    db.init_app(app)

    with app.app_context():
        from models import UrlClassification  # Import models here to avoid circular import
        db.create_all()  # Create tables if they don't exist

    # Helper method for serialization
    def model_as_dict(self):
        return {col.name: getattr(self, col.name) for col in self.__table__.columns}
    UrlClassification.as_dict = model_as_dict

    @app.route('/urls', methods=['GET'])
    def get_urls():
        urls = UrlClassification.query.all()
        return jsonify([url.as_dict() for url in urls])

    @app.route('/urls/<int:id>', methods=['GET'])
    def get_url(id):
        url = UrlClassification.query.get_or_404(id)
        return jsonify(url.as_dict())

    @app.route('/urls', methods=['POST'])
    def create_url():
        data = request.json
        url = UrlClassification(**data)
        db.session.add(url)
        db.session.commit()
        return jsonify(url.as_dict()), 201

    @app.route('/urls/<int:id>', methods=['PUT'])
    def update_url(id):
        url = UrlClassification.query.get_or_404(id)
        data = request.json
        for key, value in data.items():
            setattr(url, key, value)
        db.session.commit()
        return jsonify(url.as_dict())

    @app.route('/urls/<int:id>', methods=['DELETE'])
    def delete_url(id):
        url = UrlClassification.query.get_or_404(id)
        db.session.delete(url)
        db.session.commit()
        return jsonify({"message": "Deleted successfully"}), 204

    @app.route('/')
    def hello():
        return 'Satellite Cybersecurity API is running!'

    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True)
