from pathlib import Path

from flask import Blueprint, render_template, send_from_directory

main_bp = Blueprint('main', __name__)
SPONSOR_IMAGE_DIRECTORY = Path(__file__).resolve().parents[2] / 'friendly' / 'imag'


@main_bp.route('/sponsors/<path:filename>')
def sponsor_image(filename):
    return send_from_directory(SPONSOR_IMAGE_DIRECTORY, filename)

@main_bp.route('/')
def index():
    return render_template('main/index.html', title="SETTIM - Accueil")


@main_bp.route('/location-engins')
def location_engins():
    return render_template(
        'main/service.html',
        title="Location d'engins",
        eyebrow="Location d'engins",
        eyebrow_key="rental_eyebrow",
        heading="Le bon équipement pour votre chantier.",
        heading_key="rental_title",
        description=(
            "SETTIM vous accompagne dans la recherche d'engins adaptés à vos opérations "
            "de levage et à vos besoins sur site."
        ),
        description_key="rental_description",
        highlight_prefix="rental",
        image="grue-mobile.jpeg",
        image_alt="Grue mobile prête à intervenir sur un site industriel",
        highlights=[
            "Décrivez votre chantier et les contraintes de votre site.",
            "Précisez le type d'opération et la période souhaitée.",
            "Échangez avec SETTIM pour étudier votre demande.",
        ],
    )


@main_bp.route('/transport-materiels')
def transport_materiels():
    return render_template(
        'main/service.html',
        title="Transport de matériels",
        eyebrow="Transport de matériels",
        eyebrow_key="transport_eyebrow",
        heading="Vos matériels acheminés avec soin.",
        heading_key="transport_title",
        description=(
            "SETTIM vous accompagne pour organiser le transport de matériels et "
            "coordonner leur acheminement selon les besoins de votre opération."
        ),
        description_key="transport_description",
        highlight_prefix="transport",
        image="transport-routier.jpeg",
        image_alt="Camion chargé pour une opération de transport de matériels",
        highlights=[
            "Indiquez la nature et les dimensions du matériel à transporter.",
            "Précisez les lieux de chargement et de livraison.",
            "Partagez vos contraintes de calendrier et d'accès.",
        ],
    )


@main_bp.route('/ingenierie-industrielle')
def ingenierie_industrielle():
    return render_template(
        'main/service.html',
        title="Ingénierie industrielle",
        eyebrow="Ingénierie industrielle",
        eyebrow_key="engineering_eyebrow",
        heading="Un appui adapté à vos projets industriels.",
        heading_key="engineering_title",
        description=(
            "SETTIM étudie vos besoins en ingénierie industrielle afin de vous orienter "
            "vers une réponse adaptée à votre projet et à votre environnement de travail."
        ),
        description_key="engineering_description",
        highlight_prefix="engineering",
        image="grue-chantier.jpeg",
        image_alt="Équipement de levage sur un site industriel",
        highlights=[
            "Présentez le contexte et les objectifs de votre projet.",
            "Partagez les contraintes techniques ou opérationnelles identifiées.",
            "Échangez avec SETTIM sur les prochaines étapes de votre demande.",
        ],
    )


@main_bp.route('/contact')
def contact():
    return render_template('main/contact.html', title="Contact | SETTIM")