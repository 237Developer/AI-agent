# Junior - AI Coding Agent CLI

> **⚠️ AVERTISSEMENT IMPORTANT**
>
> Je déconseille fortement d'utiliser cet outil si vous n'êtes pas développeur ou si vous ne comprenez pas son fonctionnement interne.
>
> Ce projet est encore en cours de développement et aucun agent IA n'est totalement sécurisé. Junior possède actuellement la capacité de :
>
> - Lire les fichiers accessibles dans son répertoire de travail.
> - Créer, modifier et écraser des fichiers.
> - Exécuter des scripts Python.
> - Explorer et lister l'arborescence des fichiers.
>
> **Utilisez-le à vos risques et périls.** Ne l'exécutez pas sur des projets critiques ou contenant des données sensibles sans supervision. Prenez le temps de comprendre son fonctionnement avant de lui donner accès à vos fichiers.

---

## 📖 Présentation du projet

**Junior** est un exercice de programmation réalisé dans le cadre du cursus [Boot.dev](https://boot.dev/), parcours _AI Agent_.

Il m'a fallu environ **20 heures de développement** pour arriver à cette version fonctionnelle.

Junior est un agent de codage en ligne de commande (CLI) qui fonctionne de manière agentique : il reçoit une demande, analyse le problème, décide des actions à effectuer, utilise les outils à sa disposition et recommence jusqu'à produire une réponse finale ou atteindre sa limite d'itérations.

### Ce que Junior sait faire

| Outil              | Description                                                              |
| ------------------ | ------------------------------------------------------------------------ |
| `get_files_info`   | Explorer un répertoire et afficher les fichiers ainsi que leurs tailles. |
| `get_file_content` | Lire le contenu d'un fichier (limité à 10 000 caractères).               |
| `write_file`       | Créer ou écraser un fichier avec du contenu.                             |
| `run_python_file`  | Exécuter un script Python avec des arguments optionnels.                 |

### Architecture agentique

```text
┌─────────────┐     ┌──────────────┐     ┌─────────────────┐
│ Votre       │────▶│ LLM via      │────▶│ Appel de        │
│ demande     │     │ OpenRouter   │     │ fonctions       │
└─────────────┘     └──────────────┘     └────────┬────────┘
                                                   │
                    ▲                              ▼
              ┌─────┴─────┐               ┌─────────────────┐
              │ Réponse   │◀──────────────│ Exécution des   │
              │ finale    │               │ outils          │
              └───────────┘               └─────────────────┘
```

L'agent peut effectuer jusqu'à **20 itérations**. À chaque étape, le modèle peut demander l'exécution d'un outil, analyser son résultat et décider de la prochaine action.

---

## 🛠️ Prérequis

- **Python 3.13 ou supérieur**
- **uv** (fortement recommandé) ou **pip**
- Une clé API [OpenRouter](https://openrouter.ai/)

### Systèmes compatibles

Le développement et les tests initiaux ont été réalisés sur **Ubuntu Linux**.

Le projet utilise Python et des bibliothèques compatibles avec plusieurs systèmes. Il devrait donc fonctionner sur les autres distributions Linux, macOS et Windows disposant d'une installation Python compatible.

Cependant, ces environnements n'ont pas tous été testés. Les retours et corrections permettant d'améliorer la compatibilité sont les bienvenus.

---

## 🚀 Installation

### 1. Cloner le projet

```bash
git clone https://github.com/237Developer/AI-agent.git
cd AI-agent
```

### 2. Vérifier Python

```bash
python --version
```

Sur certaines distributions Linux, utilisez plutôt :

```bash
python3 --version
```

Vous devez disposer de Python 3.13 ou supérieur.

### 3. Installer les dépendances et Junior

Je recommande fortement **uv plutôt que pip**. Il simplifie la gestion des environnements Python, des dépendances et l'installation des outils CLI.

#### Option A : avec uv (recommandée)

Si uv est déjà installé :

```bash
uv tool install --editable .
```

Cette commande installe Junior comme un outil CLI global, en mode éditable.

Vous pouvez ensuite utiliser la commande `junior` depuis n'importe quel répertoire de votre terminal.

Si vous souhaitez également installer les dépendances dans l'environnement virtuel local du projet pour le développement :

```bash
uv sync
```

**Installer uv si nécessaire :**

Linux et macOS :

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Windows (PowerShell) :

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

Après l'installation, redémarrez votre terminal si nécessaire.

Si la commande `junior` n'est pas reconnue, vérifiez que le répertoire des exécutables de uv est bien présent dans votre variable d'environnement `PATH`.

#### Option B : avec pip

Si vous préférez pip, vous devez d'abord créer un environnement virtuel.

Linux et macOS :

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Windows (PowerShell) :

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

Installez ensuite le projet :

```bash
python -m pip install -e .
```

La commande `junior` sera alors disponible dans le terminal tant que l'environnement virtuel est activé.

**Installer pip si nécessaire :**

Vérifiez d'abord sa disponibilité :

```bash
python -m pip --version
```

Si pip est absent, essayez :

```bash
python -m ensurepip --upgrade
```

Sur Ubuntu/Debian, si nécessaire :

```bash
sudo apt update
sudo apt install python3-pip python3-venv
```

Sur les autres distributions Linux, utilisez le gestionnaire de paquets de votre distribution pour installer pip et le module venv.

> **Note :** `ensurepip` n'est pas disponible dans toutes les installations Python. Si cette commande échoue, utilisez le gestionnaire de paquets de votre système.

---

## 🔑 Configuration de la clé API

Junior utilise OpenRouter pour communiquer avec le modèle de langage.

À la racine du projet, copiez le fichier d'exemple :

```bash
cp .env.example .env
```

Sur Windows, vous pouvez également copier le fichier manuellement.

Ouvrez ensuite `.env` et ajoutez votre clé API :

```env
OPENROUTER_API_KEY=sk-or-v1-votre-cle-ici
```

Vous pouvez obtenir une clé sur [OpenRouter](https://openrouter.ai/).

> **Important :** Junior utilise le SDK OpenAI avec l'URL de base d'OpenRouter (`https://openrouter.ai/api/v1`). Il vous faut donc une clé API OpenRouter, et non une clé OpenAI classique.
>
> Ne partagez jamais votre fichier `.env` et ne publiez jamais votre clé API sur GitHub.

---

## ▶️ Utilisation

Après l'installation, vous pouvez lancer Junior avec la commande :

```bash
junior "votre demande ici"
```

### Syntaxe

```bash
junior "votre demande ici" --verbose
```

L'option `--verbose` permet d'afficher des informations supplémentaires sur le fonctionnement de l'agent et les appels d'outils.

### Exemples de prompts

#### Exploration et lecture

```bash
# Lister les fichiers du projet
junior "liste tous les fichiers du projet"

# Lire un fichier spécifique
junior "lis main.py et explique-moi ce qu'il fait"

# Explorer un répertoire
junior "montre-moi la structure du dossier functions/"
```

#### Création et modification de code

```bash
# Créer un fichier
junior "crée un fichier hello.py qui affiche Hello World"

# Modifier un fichier existant
junior "ajoute un commentaire en haut de main.py pour expliquer son objectif"

# Améliorer un fichier
junior "ajoute la gestion des erreurs pour les fichiers binaires dans get_file_content.py"
```

#### Exécution de code

```bash
# Exécuter un script Python
junior "exécute examples/calculator/main.py"

# Exécuter un script avec des arguments
junior "lance test_get_files_info.py avec l'argument --verbose"
```

#### Débogage et tests

```bash
# Exécuter les tests
junior "exécute les tests présents dans le dossier tests/"

# Activer le mode verbose
junior "lis config.py" --verbose
```

#### Tâches complexes

```bash
# Analyser l'architecture du projet
junior "analyse le projet et crée un fichier SUMMARY.md qui résume son architecture"

# Rechercher les tests
junior "trouve les fichiers de test et vérifie s'ils passent"
```

---

## 🧠 Gestion de l'historique des conversations

**Junior ne conserve actuellement pas l'historique des conversations entre deux sessions.**

Concrètement, lorsque vous quittez Junior et que vous lancez une nouvelle commande, l'agent démarre une nouvelle conversation. Il ne se souvient donc pas automatiquement des demandes précédentes, des modifications effectuées ou du contexte des échanges antérieurs.

L'historique est conservé uniquement pendant l'exécution de la session en cours.

L'ajout d'un système de persistance des conversations, permettant notamment de reprendre un travail là où on l'avait laissé, fait partie des améliorations envisageables.

**Toute contribution sur ce point serait particulièrement appréciée !**

---

## 📁 Structure du projet

```text
ia-agent/
├── .env                 # Votre clé API (à ne jamais commit)
├── .env.example         # Modèle de configuration
├── .gitignore
├── .python-version      # Version Python requise
├── pyproject.toml       # Configuration du projet et commande CLI
├── uv.lock              # Fichier de verrouillage des dépendances
├── README.md
├── main.py              # Point d'entrée CLI et boucle agentique
├── config.py            # Constantes et configuration
├── call_function.py     # Dispatcher des appels d'outils
├── functions/           # Implémentation des outils
│   ├── get_files_info.py
│   ├── get_file_content.py
│   ├── write_file.py
│   └── run_python_file.py
├── prompts/
│   └── prompts.py       # Instructions système de l'agent
├── examples/
│   └── calculator/      # Exemple de script Python
└── tests/               # Tests unitaires
```

---

## ⚙️ Configuration avancée

### Modèle de langage utilisé

Par défaut, Junior utilise :

```python
model="nvidia/nemotron-3-ultra-550b-a55b:free"
```

Ce modèle peut être remplacé dans `main.py` par un autre modèle disponible sur OpenRouter.

### Limite de lecture des fichiers

Dans `config.py` :

```python
character_limit = 10_000
```

### Nombre maximal d'itérations

La boucle agentique est limitée à 20 itérations dans `main.py`.

---

## 🧪 Exécuter les tests

Avec uv :

```bash
uv run pytest tests/
```

Avec pip, après activation de l'environnement virtuel :

```bash
python -m pip install pytest
python -m pytest tests/ -v
```

---

## 🤝 Contributions

Junior est avant tout un projet éducatif, mais je suis ouvert aux contributions !

Vous pouvez notamment contribuer à :

- L'amélioration de la sécurité de l'agent.
- L'ajout de nouveaux outils.
- La gestion des erreurs.
- La compatibilité avec d'autres systèmes d'exploitation.
- La persistance de l'historique des conversations.
- L'amélioration générale de l'architecture et des performances.

Les issues, suggestions et pull requests sont les bienvenues.

---

## 📝 Licence et auteur

Projet éducatif réalisé dans le cadre du parcours **AI Agent de Boot.dev**.

Environ 20 heures de développement et d'apprentissage.

---

> **Rappel final :** Junior peut lire et modifier des fichiers ainsi qu'exécuter du code Python. Même si des restrictions sont prévues dans son fonctionnement, elles ne garantissent pas une sécurité absolue. Utilisez-le avec prudence et sous votre responsabilité.
