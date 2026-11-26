/**
 * Script principal - SETTIM Front-End
 * Gère les interactions utilisateur de base et l'interactivité des composants.
 */

document.addEventListener('DOMContentLoaded', () => {
    const ctaButton = document.getElementById('ctaButton');

    if (ctaButton) {
        ctaButton.addEventListener('click', () => {
            console.log("Bouton principal cliqué.");
            alert("Bienvenue sur la plateforme SETTIM. Le module interactif se chargera ici.");
        });
    }
});