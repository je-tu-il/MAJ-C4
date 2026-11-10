# 🚗 Mise à Jour Firmware & Cartographie PSA NAC (Citroën C4)

> **Documentation technique et procédure officielle** pour la mise à jour du firmware du système multimédia embarqué **NAC (Navigation Connectée)** et de la cartographie GPS TomTom sur les véhicules du groupe Stellantis / PSA (notamment Citroën C4, C4 Spacetourer, C3, C5 Aircross, Peugeot 308/3008).

---

## 🎯 Vue d'ensemble du Guide

Le fichier PDF inclus détaille la méthode rigoureuse pour installer en toute sécurité les mises à jour logicielles sur l'ordinateur de bord NAC (Continental) :
- **Mise à jour Firmware (Écran tactile / Système d'exploitation)** : résout les lenteurs, améliore la connectivité Apple CarPlay / Android Auto et comble les failles de sécurité.
- **Mise à jour Cartographie (TomTom 3D)** : actualise le réseau routier européen, les limitations de vitesse et les points d'intérêt.

---

## 🏗️ Structure du Dossier

```
MAJ C4/
├── Tutorial_NAC_Mise_à_jour_firmware_ou_cartographie.pdf # Guide illustré complet pas-à-pas
└── README.md                                             # Synthèse technique et aide-mémoire
```

---

## ⚙️ Synthèse de la Procédure USB

### 1. Préparation de la Clé USB
- **Capacité** : Clé USB 2.0 ou 3.0 de **16 Go à 32 Go** (marque reconnue de type SanDisk, Kingston).
- **Formatage** : Impérativement formatée en **FAT32** avec taille d'allocation de **32 Ko (32768 octets)** et table de partitionnement **MBR** (les clés en exFAT ou NTFS ne sont pas reconnues par le NAC).

### 2. Arborescence des Fichiers sur la Clé
Décompresser l'archive officielle téléchargée via l'application Citroën Update :
```text
X:\
├── license_*.key              # Fichier de licence numérique lié au numéro de série VIN (si requis)
└── SWL/                       # Dossier système contenant les fichiers de patch tar
    └── 00131503.../
        ├── Certificat/
        └── Data/
```

### 3. Procédure dans le Véhicule
> ⚠️ **RÈGLE CRITIQUE : MOTEUR TOURNANT OBLIGATOIRE**  
> L'installation dure entre **30 et 50 minutes**. Le véhicule doit obligatoirement avoir son **moteur en marche** et le système **Start & Stop désactivé** pour empêcher le boîtier BSI de basculer en "Mode Économie d'Énergie", ce qui briquerait définitivement l'écran NAC.

1. Démarrer le moteur du véhicule en extérieur (pas dans un garage fermé).
2. Désactiver le Start & Stop.
3. Insérer la clé USB dans le port USB principal (généralement situé sous la console centrale).
4. Suivre les invites sur l'écran tactile : valider la mise à jour logicielle ou cartographique.
5. Ne couper le contact sous aucun prétexte avant le redémarrage complet et le retour à l'écran d'accueil normal.

---

## 🤖 Guide de Reprise pour une IA

Si vous devez automatiser ou assister un utilisateur pour ce processus :
1. **Script de Formatage & Copie Automatisé** :
   - Écrire un script PowerShell téléchargeant l'archive officielle Stellantis selon le VIN, vérifiant le SHA-256 du fichier `.tar`, et formatant la clé USB avec la commande `Format-Volume -FileSystem FAT32 -AllocationUnitSize 32KB`.
2. **Identification des Versions de NAC (Wave 2, Wave 3, Wave 4)** :
   - Wave 2 (Citroën C4 II / Picasso) : firmwares commençant par `21.xx.xx.xx`.
   - Wave 3 / Wave 4 (C4 III / C5 Aircross) : firmwares commençant par `42.xx.xx.xx` ou `44.xx.xx.xx`.
