#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script de Validation de la Base de Données
Projet Web-Mapping - Bassins de Production du Cameroun
Génère un rapport de validation complet au format TXT
"""

import psycopg2
from datetime import datetime
import re

# ============================================================================
# CONFIGURATION DE LA CONNEXION
# ============================================================================
DB_CONFIG = {
    'host': 'dpg-d5gnreogjchc73f1ppp0-a.frankfurt-postgres.render.com',
    'database': 'traitement_qasa',
    'user': 'traitement_qasa_user',
    'password': '6kmEu9eLyKcf3xDg0x55cM5mMXobCGdh',
    'port': 5432
}


OUTPUT_FILE = f'rapport_validation_{datetime.now().strftime("%Y%m%d_%H%M%S")}.txt'

# ============================================================================
# CLASSE DE VALIDATION
# ============================================================================
class ValidateurBDD:
    def __init__(self, config):
        self.config = config
        self.conn = None
        self.cursor = None
        self.rapport = []
        self.score_total = 0
        self.score_max = 100
        
    def connecter(self):
        """Établit la connexion à la base de données"""
        try:
            self.conn = psycopg2.connect(**self.config)
            self.cursor = self.conn.cursor()
            self.ajouter_ligne("="*80)
            self.ajouter_ligne("RAPPORT DE VALIDATION DE LA BASE DE DONNÉES")
            self.ajouter_ligne("Projet Web-Mapping - Bassins de Production du Cameroun")
            self.ajouter_ligne("="*80)
            self.ajouter_ligne(f"Date: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}")
            self.ajouter_ligne(f"Base: {self.config['database']}")
            self.ajouter_ligne("="*80)
            self.ajouter_ligne("")
            return True
        except Exception as e:
            self.ajouter_ligne(f"ERREUR DE CONNEXION: {str(e)}")
            return False
    
    def deconnecter(self):
        """Ferme la connexion"""
        if self.cursor:
            self.cursor.close()
        if self.conn:
            self.conn.close()
    
    def ajouter_ligne(self, texte):
        """Ajoute une ligne au rapport"""
        self.rapport.append(texte)
    
    def executer_requete(self, query):
        """Exécute une requête et retourne le résultat"""
        try:
            self.cursor.execute(query)
            return self.cursor.fetchall()
        except Exception as e:
            return None
    
    def compter(self, query):
        """Retourne un compte unique"""
        result = self.executer_requete(query)
        return result[0][0] if result else 0
    
    # ========================================================================
    # 1. COUVERTURE GÉOGRAPHIQUE
    # ========================================================================
    def valider_couverture_geographique(self):
        """Validation des divisions administratives"""
        self.ajouter_ligne("1. COUVERTURE GÉOGRAPHIQUE")
        self.ajouter_ligne("-" * 80)
        
        score_section = 0
        points_max = 20
        
        # 1.1 Nombre de régions
        nb_regions = self.compter("SELECT COUNT(*) FROM regions")
        self.ajouter_ligne(f"   Régions: {nb_regions}/10 {'✓' if nb_regions == 10 else '✗'}")
        if nb_regions == 10:
            score_section += 3
        
        # 1.2 Nombre de départements
        nb_depts = self.compter("SELECT COUNT(*) FROM departements")
        self.ajouter_ligne(f"   Départements: {nb_depts}/58 {'✓' if nb_depts == 58 else '✗'}")
        if nb_depts == 58:
            score_section += 3
        
        # 1.3 Nombre de communes
        nb_communes = self.compter("SELECT COUNT(*) FROM communes")
        self.ajouter_ligne(f"   Communes: {nb_communes}/360 (min) {'✓' if nb_communes >= 360 else '✗'}")
        if nb_communes >= 360:
            score_section += 3
        elif nb_communes >= 300:
            score_section += 2
        
        # 1.4 Régions sans géométrie
        regions_sans_geom = self.compter("SELECT COUNT(*) FROM regions WHERE geom IS NULL")
        self.ajouter_ligne(f"   Régions sans géométrie: {regions_sans_geom} {'✓' if regions_sans_geom == 0 else '✗'}")
        if regions_sans_geom == 0:
            score_section += 3
        
        # 1.5 Départements sans géométrie
        depts_sans_geom = self.compter("SELECT COUNT(*) FROM departements WHERE geom IS NULL")
        self.ajouter_ligne(f"   Départements sans géométrie: {depts_sans_geom} {'✓' if depts_sans_geom == 0 else '✗'}")
        if depts_sans_geom == 0:
            score_section += 3
        
        # 1.6 Communes sans géométrie
        communes_sans_geom = self.compter("SELECT COUNT(*) FROM communes WHERE geom IS NULL")
        pct_communes_avec_geom = ((nb_communes - communes_sans_geom) / nb_communes * 100) if nb_communes > 0 else 0
        self.ajouter_ligne(f"   Communes avec géométrie: {pct_communes_avec_geom:.1f}% {'✓' if pct_communes_avec_geom >= 95 else '✗'}")
        if pct_communes_avec_geom >= 95:
            score_section += 2
        
        # 1.7 Intégrité référentielle
        depts_orphelins = self.compter("SELECT COUNT(*) FROM departements WHERE region_id NOT IN (SELECT id FROM regions)")
        communes_orphelines = self.compter("SELECT COUNT(*) FROM communes WHERE departement_id NOT IN (SELECT id FROM departements)")
        self.ajouter_ligne(f"   Départements orphelins: {depts_orphelins} {'✓' if depts_orphelins == 0 else '✗'}")
        self.ajouter_ligne(f"   Communes orphelines: {communes_orphelines} {'✓' if communes_orphelines == 0 else '✗'}")
        if depts_orphelins == 0 and communes_orphelines == 0:
            score_section += 3
        
        self.ajouter_ligne(f"\n   Score section: {score_section}/{points_max}")
        self.score_total += score_section
        self.ajouter_ligne("")
        
    # ========================================================================
    # 2. COUVERTURE AGRICULTURE
    # ========================================================================
    def valider_agriculture(self):
        """Validation de la filière Agriculture"""
        self.ajouter_ligne("2. COUVERTURE AGRICULTURE")
        self.ajouter_ligne("-" * 80)
        
        score_section = 0
        points_max = 15
        
        # 2.1 Catégories agricoles
        nb_cat_agr = self.compter("""
            SELECT COUNT(*) FROM categories_produits
            WHERE filiere_id = (SELECT id FROM filieres WHERE code = 'AGR')
        """)
        self.ajouter_ligne(f"   Catégories agricoles: {nb_cat_agr}/5 (min) {'✓' if nb_cat_agr >= 5 else '✗'}")
        if nb_cat_agr >= 5:
            score_section += 2
        
        # 2.2 Produits agricoles
        nb_prod_agr = self.compter("""
            SELECT COUNT(*) FROM produits p
            JOIN categories_produits c ON p.categorie_id = c.id
            WHERE c.filiere_id = (SELECT id FROM filieres WHERE code = 'AGR')
        """)
        self.ajouter_ligne(f"   Produits agricoles: {nb_prod_agr}/15 (min) {'✓' if nb_prod_agr >= 15 else '✗'}")
        if nb_prod_agr >= 15:
            score_section += 3
        elif nb_prod_agr >= 10:
            score_section += 2
        
        # 2.3 Produits obligatoires
        produits_obligatoires = ['Cacao', 'Cafe', 'Mais', 'Manioc', 'Riz', 
                                'Banane plantain', 'Coton', 'Arachide', 'Sorgho', 'Igname']
        
        for produit in produits_obligatoires:
            nb_regions = self.compter(f"""
                SELECT COUNT(DISTINCT pr.region_id) 
                FROM productions pr
                JOIN produits p ON pr.produit_id = p.id
                WHERE p.nom ILIKE '%{produit}%'
            """)
            present = self.compter(f"SELECT COUNT(*) FROM produits WHERE nom ILIKE '%{produit}%'")
            symbole = '✓' if present > 0 else '✗'
            self.ajouter_ligne(f"   - {produit}: {'Présent' if present > 0 else 'Absent'} ({nb_regions} régions) {symbole}")
            if present > 0 and nb_regions >= 3:
                score_section += 1
        
        self.ajouter_ligne(f"\n   Score section: {score_section}/{points_max}")
        self.score_total += score_section
        self.ajouter_ligne("")
    
    # ========================================================================
    # 3. COUVERTURE ÉLEVAGE
    # ========================================================================
    def valider_elevage(self):
        """Validation de la filière Élevage"""
        self.ajouter_ligne("3. COUVERTURE ÉLEVAGE")
        self.ajouter_ligne("-" * 80)
        
        score_section = 0
        points_max = 15
        
        # 3.1 Catégories élevage
        nb_cat_elv = self.compter("""
            SELECT COUNT(*) FROM categories_produits
            WHERE filiere_id = (SELECT id FROM filieres WHERE code = 'ELV')
        """)
        self.ajouter_ligne(f"   Catégories d'élevage: {nb_cat_elv}/4 (min) {'✓' if nb_cat_elv >= 4 else '✗'}")
        if nb_cat_elv >= 4:
            score_section += 3
        
        # 3.2 Produits élevage
        nb_prod_elv = self.compter("""
            SELECT COUNT(*) FROM produits p
            JOIN categories_produits c ON p.categorie_id = c.id
            WHERE c.filiere_id = (SELECT id FROM filieres WHERE code = 'ELV')
        """)
        self.ajouter_ligne(f"   Produits d'élevage: {nb_prod_elv}/8 (min) {'✓' if nb_prod_elv >= 8 else '✗'}")
        if nb_prod_elv >= 8:
            score_section += 3
        
        # 3.3 Types d'élevage obligatoires
        types_elevage = ['Bovin', 'Ovin', 'Caprin', 'Volaille', 'Porcin']
        
        for type_elv in types_elevage:
            present = self.compter(f"SELECT COUNT(*) FROM produits WHERE nom ILIKE '%{type_elv}%'")
            nb_regions = self.compter(f"""
                SELECT COUNT(DISTINCT pr.region_id) 
                FROM productions pr
                JOIN produits p ON pr.produit_id = p.id
                WHERE p.nom ILIKE '%{type_elv}%'
            """)
            symbole = '✓' if present > 0 else '✗'
            self.ajouter_ligne(f"   - {type_elv}: {'Présent' if present > 0 else 'Absent'} ({nb_regions} régions) {symbole}")
            if present > 0 and nb_regions >= 3:
                score_section += 1.8
        
        self.ajouter_ligne(f"\n   Score section: {score_section:.1f}/{points_max}")
        self.score_total += score_section
        self.ajouter_ligne("")
    
    # ========================================================================
    # 4. COUVERTURE PÊCHE
    # ========================================================================
    def valider_peche(self):
        """Validation de la filière Pêche"""
        self.ajouter_ligne("4. COUVERTURE PÊCHE")
        self.ajouter_ligne("-" * 80)
        
        score_section = 0
        points_max = 10
        
        # 4.1 Catégories pêche
        nb_cat_pch = self.compter("""
            SELECT COUNT(*) FROM categories_produits
            WHERE filiere_id = (SELECT id FROM filieres WHERE code = 'PCH')
        """)
        self.ajouter_ligne(f"   Catégories de pêche: {nb_cat_pch}/2 (min) {'✓' if nb_cat_pch >= 2 else '✗'}")
        if nb_cat_pch >= 2:
            score_section += 2
        
        # 4.2 Produits pêche
        nb_prod_pch = self.compter("""
            SELECT COUNT(*) FROM produits p
            JOIN categories_produits c ON p.categorie_id = c.id
            WHERE c.filiere_id = (SELECT id FROM filieres WHERE code = 'PCH')
        """)
        self.ajouter_ligne(f"   Produits de pêche: {nb_prod_pch}/6 (min) {'✓' if nb_prod_pch >= 6 else '✗'}")
        if nb_prod_pch >= 6:
            score_section += 2
        
        # 4.3 Zones halieutiques
        nb_zones = self.compter("SELECT COUNT(*) FROM zones_halieutiques")
        self.ajouter_ligne(f"   Zones halieutiques: {nb_zones}/10 (min) {'✓' if nb_zones >= 10 else '✗'}")
        if nb_zones >= 10:
            score_section += 3
        
        # 4.4 Zones obligatoires
        zones_obligatoires = ['Lac Tchad', 'Fleuve Sanaga', 'Fleuve Benoue', 
                             'Littoral Kribi', 'Littoral Douala', 'Lac Nyos', 'Fleuve Wouri']
        
        for zone in zones_obligatoires:
            present = self.compter(f"SELECT COUNT(*) FROM zones_halieutiques WHERE nom ILIKE '%{zone}%'")
            symbole = '✓' if present > 0 else '✗'
            self.ajouter_ligne(f"   - {zone}: {'Présent' if present > 0 else 'Absent'} {symbole}")
            if present > 0:
                score_section += 0.43
        
        self.ajouter_ligne(f"\n   Score section: {score_section:.1f}/{points_max}")
        self.score_total += score_section
        self.ajouter_ligne("")
    
    # ========================================================================
    # 5. QUALITÉ DES DONNÉES DE PRODUCTION
    # ========================================================================
    def valider_qualite_productions(self):
        """Validation de la qualité des données de production"""
        self.ajouter_ligne("5. QUALITÉ DES DONNÉES DE PRODUCTION")
        self.ajouter_ligne("-" * 80)
        
        score_section = 0
        points_max = 15
        
        # 5.1 Nombre total de productions
        nb_productions = self.compter("SELECT COUNT(*) FROM productions")
        self.ajouter_ligne(f"   Nombre de productions: {nb_productions}/500 (min) {'✓' if nb_productions >= 500 else '✗'}")
        if nb_productions >= 1000:
            score_section += 3
        elif nb_productions >= 500:
            score_section += 2
        
        # 5.2 Complétude des champs obligatoires
        avec_produit = self.compter("SELECT COUNT(*) FROM productions WHERE produit_id IS NOT NULL")
        avec_annee = self.compter("SELECT COUNT(*) FROM productions WHERE annee IS NOT NULL")
        avec_quantite = self.compter("SELECT COUNT(*) FROM productions WHERE quantite IS NOT NULL")
        
        pct_produit = (avec_produit / nb_productions * 100) if nb_productions > 0 else 0
        pct_annee = (avec_annee / nb_productions * 100) if nb_productions > 0 else 0
        pct_quantite = (avec_quantite / nb_productions * 100) if nb_productions > 0 else 0
        
        self.ajouter_ligne(f"   Complétude produit_id: {pct_produit:.1f}% {'✓' if pct_produit == 100 else '✗'}")
        self.ajouter_ligne(f"   Complétude annee: {pct_annee:.1f}% {'✓' if pct_annee == 100 else '✗'}")
        self.ajouter_ligne(f"   Complétude quantite: {pct_quantite:.1f}% {'✓' if pct_quantite == 100 else '✗'}")
        
        if pct_produit == 100 and pct_annee == 100 and pct_quantite == 100:
            score_section += 3
        
        # 5.3 Localisation géographique
        avec_geo = self.compter("""
            SELECT COUNT(*) FROM productions 
            WHERE commune_id IS NOT NULL OR departement_id IS NOT NULL OR region_id IS NOT NULL
        """)
        pct_geo = (avec_geo / nb_productions * 100) if nb_productions > 0 else 0
        self.ajouter_ligne(f"   Avec localisation: {pct_geo:.1f}% {'✓' if pct_geo == 100 else '✗'}")
        if pct_geo == 100:
            score_section += 3
        
        # 5.4 Champs recommandés
        avec_valeur = self.compter("SELECT COUNT(*) FROM productions WHERE valeur_fcfa IS NOT NULL")
        pct_valeur = (avec_valeur / nb_productions * 100) if nb_productions > 0 else 0
        self.ajouter_ligne(f"   Avec valeur_fcfa: {pct_valeur:.1f}% {'✓' if pct_valeur >= 80 else '✗'}")
        if pct_valeur >= 80:
            score_section += 2
        
        # 5.5 Cohérence des données
        valeurs_negatives = self.compter("SELECT COUNT(*) FROM productions WHERE quantite < 0 OR valeur_fcfa < 0")
        annees_invalides = self.compter("SELECT COUNT(*) FROM productions WHERE annee < 1990 OR annee > 2026")
        
        self.ajouter_ligne(f"   Valeurs négatives: {valeurs_negatives} {'✓' if valeurs_negatives == 0 else '✗'}")
        self.ajouter_ligne(f"   Années invalides: {annees_invalides} {'✓' if annees_invalides == 0 else '✗'}")
        
        if valeurs_negatives == 0 and annees_invalides == 0:
            score_section += 2
        
        # 5.6 Couverture temporelle
        nb_annees = self.compter("SELECT COUNT(DISTINCT annee) FROM productions")
        self.ajouter_ligne(f"   Années couvertes: {nb_annees}/3 (min) {'✓' if nb_annees >= 3 else '✗'}")
        if nb_annees >= 3:
            score_section += 2
        
        self.ajouter_ligne(f"\n   Score section: {score_section}/{points_max}")
        self.score_total += score_section
        self.ajouter_ligne("")
    
    # ========================================================================
    # 6. BASSINS DE PRODUCTION
    # ========================================================================
    def valider_bassins(self):
        """Validation des bassins de production"""
        self.ajouter_ligne("6. BASSINS DE PRODUCTION")
        self.ajouter_ligne("-" * 80)
        
        score_section = 0
        points_max = 10
        
        # 6.1 Nombre de bassins
        nb_bassins = self.compter("SELECT COUNT(*) FROM bassins_production")
        self.ajouter_ligne(f"   Nombre de bassins: {nb_bassins}/15 (min) {'✓' if nb_bassins >= 15 else '✗'}")
        if nb_bassins >= 25:
            score_section += 3
        elif nb_bassins >= 15:
            score_section += 2
        
        # 6.2 Bassins avec géométrie
        bassins_sans_geom = self.compter("SELECT COUNT(*) FROM bassins_production WHERE geom IS NULL")
        self.ajouter_ligne(f"   Bassins sans géométrie: {bassins_sans_geom} {'✓' if bassins_sans_geom == 0 else '✗'}")
        if bassins_sans_geom == 0:
            score_section += 2
        
        # 6.3 Bassins avec communes
        bassins_peu_communes = self.compter("""
            SELECT COUNT(*) FROM bassins_production bp
            WHERE (SELECT COUNT(*) FROM bassin_communes WHERE bassin_id = bp.id) < 3
        """)
        self.ajouter_ligne(f"   Bassins avec < 3 communes: {bassins_peu_communes} {'✓' if bassins_peu_communes == 0 else '✗'}")
        if bassins_peu_communes == 0:
            score_section += 2
        
        # 6.4 Bassins obligatoires
        bassins_obligatoires = [
            ('Cacaoyer', 'AGR'),
            ('Cotonnier', 'AGR'),
            ('Maïs', 'AGR'),
            ('Bananier', 'AGR'),
            ('Bovin', 'ELV'),
            ('Pêche', 'PCH')
        ]
        
        for bassin, _ in bassins_obligatoires:
            present = self.compter(f"SELECT COUNT(*) FROM bassins_production WHERE nom ILIKE '%{bassin}%'")
            symbole = '✓' if present > 0 else '✗'
            self.ajouter_ligne(f"   - Bassin {bassin}: {'Présent' if present > 0 else 'Absent'} {symbole}")
            if present > 0:
                score_section += 0.5
        
        self.ajouter_ligne(f"\n   Score section: {score_section:.1f}/{points_max}")
        self.score_total += score_section
        self.ajouter_ligne("")
    
    # ========================================================================
    # 7. INFRASTRUCTURES
    # ========================================================================
    def valider_infrastructures(self):
        """Validation des infrastructures"""
        self.ajouter_ligne("7. INFRASTRUCTURES")
        self.ajouter_ligne("-" * 80)
        
        score_section = 0
        points_max = 5
        
        # 7.1 Nombre total
        nb_infra = self.compter("SELECT COUNT(*) FROM infrastructures")
        self.ajouter_ligne(f"   Nombre d'infrastructures: {nb_infra}/50 (min) {'✓' if nb_infra >= 50 else '✗'}")
        if nb_infra >= 100:
            score_section += 2
        elif nb_infra >= 50:
            score_section += 1
        
        # 7.2 Par type
        nb_marches = self.compter("SELECT COUNT(*) FROM infrastructures WHERE type_infrastructure ILIKE '%marche%'")
        nb_abattoirs = self.compter("SELECT COUNT(*) FROM infrastructures WHERE type_infrastructure ILIKE '%abattoir%'")
        nb_ports = self.compter("SELECT COUNT(*) FROM infrastructures WHERE type_infrastructure ILIKE '%port%'")
        
        self.ajouter_ligne(f"   Marchés: {nb_marches}/20 (min) {'✓' if nb_marches >= 20 else '✗'}")
        self.ajouter_ligne(f"   Abattoirs: {nb_abattoirs}/10 (min) {'✓' if nb_abattoirs >= 10 else '✗'}")
        self.ajouter_ligne(f"   Ports de pêche: {nb_ports}/5 (min) {'✓' if nb_ports >= 5 else '✗'}")
        
        if nb_marches >= 20 and nb_abattoirs >= 10 and nb_ports >= 5:
            score_section += 2
        
        # 7.3 Avec géométrie
        infra_sans_geom = self.compter("SELECT COUNT(*) FROM infrastructures WHERE geom IS NULL")
        self.ajouter_ligne(f"   Infrastructures sans géométrie: {infra_sans_geom} {'✓' if infra_sans_geom == 0 else '✗'}")
        if infra_sans_geom == 0:
            score_section += 1
        
        self.ajouter_ligne(f"\n   Score section: {score_section}/{points_max}")
        self.score_total += score_section
        self.ajouter_ligne("")
    
    # ========================================================================
    # 8. VALIDATION TECHNIQUE
    # ========================================================================
    def valider_technique(self):
        """Validation technique (intégrité, unicité)"""
        self.ajouter_ligne("8. VALIDATION TECHNIQUE")
        self.ajouter_ligne("-" * 80)
        
        score_section = 0
        points_max = 10
        
        # 8.1 Intégrité référentielle
        erreurs_fk = 0
        
        erreurs_fk += self.compter("SELECT COUNT(*) FROM productions WHERE produit_id NOT IN (SELECT id FROM produits)")
        erreurs_fk += self.compter("SELECT COUNT(*) FROM produits WHERE categorie_id NOT IN (SELECT id FROM categories_produits)")
        erreurs_fk += self.compter("SELECT COUNT(*) FROM categories_produits WHERE filiere_id NOT IN (SELECT id FROM filieres)")
        
        self.ajouter_ligne(f"   Erreurs d'intégrité référentielle: {erreurs_fk} {'✓' if erreurs_fk == 0 else '✗'}")
        if erreurs_fk == 0:
            score_section += 5
        
        # 8.2 Unicité des codes
        doublons_regions = self.compter("SELECT COUNT(*) FROM (SELECT code_region FROM regions GROUP BY code_region HAVING COUNT(*) > 1) AS d")
        doublons_depts = self.compter("SELECT COUNT(*) FROM (SELECT code_departement FROM departements GROUP BY code_departement HAVING COUNT(*) > 1) AS d")
        doublons_communes = self.compter("SELECT COUNT(*) FROM (SELECT code_commune FROM communes GROUP BY code_commune HAVING COUNT(*) > 1) AS d")
        
        total_doublons = doublons_regions + doublons_depts + doublons_communes
        
        self.ajouter_ligne(f"   Codes en doublon: {total_doublons} {'✓' if total_doublons == 0 else '✗'}")
        if total_doublons == 0:
            score_section += 3
        
        # 8.3 SRID
        srid_regions = self.executer_requete("SELECT DISTINCT ST_SRID(geom) FROM regions WHERE geom IS NOT NULL")
        srid_ok = all(str(s[0]) == '4326' for s in srid_regions) if srid_regions else False
        
        self.ajouter_ligne(f"   SRID correct (4326): {'✓' if srid_ok else '✗'}")
        if srid_ok:
            score_section += 2
        
        self.ajouter_ligne(f"\n   Score section: {score_section}/{points_max}")
        self.score_total += score_section
        self.ajouter_ligne("")
    
    # ========================================================================
    # 9. SCORE FINAL
    # ========================================================================
    def generer_score_final(self):
        """Génère le score final et l'interprétation"""
        self.ajouter_ligne("="*80)
        self.ajouter_ligne("SCORE FINAL DE VALIDATION")
        self.ajouter_ligne("="*80)
        
        pourcentage = (self.score_total / self.score_max) * 100
        
        self.ajouter_ligne(f"\nScore obtenu: {self.score_total:.1f}/{self.score_max}")
        self.ajouter_ligne(f"Pourcentage: {pourcentage:.1f}%")
        self.ajouter_ligne("")
        
        if pourcentage >= 90:
            niveau = "EXCELLENT"
            commentaire = "Base de données de qualité excellente, prête pour la production."
        elif pourcentage >= 75:
            niveau = "ACCEPTABLE"
            commentaire = "Qualité acceptable, quelques améliorations nécessaires."
        else:
            niveau = "INSUFFISANT"
            commentaire = "Qualité insuffisante, corrections majeures requises."
        
        self.ajouter_ligne(f"Niveau de qualité: {niveau}")
        self.ajouter_ligne(f"Commentaire: {commentaire}")
        self.ajouter_ligne("")
        self.ajouter_ligne("="*80)
    
    # ========================================================================
    # EXÉCUTION COMPLÈTE
    # ========================================================================
    def executer_validation_complete(self):
        """Exécute toutes les validations"""
        if not self.connecter():
            return False
        
        try:
            self.valider_couverture_geographique()
            self.valider_agriculture()
            self.valider_elevage()
            self.valider_peche()
            self.valider_qualite_productions()
            self.valider_bassins()
            self.valider_infrastructures()
            self.valider_technique()
            self.generer_score_final()
            
            return True
        except Exception as e:
            self.ajouter_ligne(f"\nERREUR LORS DE LA VALIDATION: {str(e)}")
            return False
        finally:
            self.deconnecter()
    
    def sauvegarder_rapport(self, fichier):
        """Sauvegarde le rapport dans un fichier"""
        with open(fichier, 'w', encoding='utf-8') as f:
            f.write('\n'.join(self.rapport))
        print(f"Rapport sauvegardé dans: {fichier}")

# ============================================================================
# EXÉCUTION PRINCIPALE
# ============================================================================
if __name__ == "__main__":
    print("Démarrage de la validation de la base de données...")
    print(f"Fichier de sortie: {OUTPUT_FILE}")
    print("-" * 80)
    
    validateur = ValidateurBDD(DB_CONFIG)
    
    if validateur.executer_validation_complete():
        validateur.sauvegarder_rapport(OUTPUT_FILE)
        print("\nValidation terminée avec succès!")
    else:
        print("\nÉchec de la validation. Vérifiez les erreurs.")
        validateur.sauvegarder_rapport(OUTPUT_FILE)