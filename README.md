# Goldreich Underground - emag-programs Repository

This repository contains projects for analysis and engineering programs.

## Projects

### 1. Goldreich Underground Web Page
The main company website with information about services and contact details.

**Files:**
- `index.html` - Home page
- `about.html` - About page
- `service-products.html` - Contractor-focused service packages
- `Contact.html` - Contact information
- `_drafts/garage.html` - Unpublished draft of the Analysis Shop
- `goldreich_underground_logo_final.png` - Company logo
- `goldreich_photo.jpg` - Company photo

**Website URL:** https://emag-programs.github.io/goldreich_underground_web_page/

### 2. T3FEM v0 Project
A computational project for 3D finite element software for analysis of underground works.

**Location:** `t3fem_v0/`

**Documentation:** See [t3fem_v0/README.md](t3fem_v0/README.md) for detailed information.

**Quick Start:** See [t3fem_v0/QUICK_START.md](t3fem_v0/QUICK_START.md) for instructions on adding your Visual Studio project files.

## Repository Structure

```
.
├── README.md                          # This file
├── index.html                         # Website home page
├── about.html                         # Website about page
├── Contact.html                       # Website contact page
├── goldreich_underground_logo_final.png
├── goldreich_photo.jpg
├── CNAME                              # GitHub Pages configuration
├── LICENSE                            # Repository license
└── t3fem_v0/                          # T3FEM project directory
    ├── README.md                      # Project documentation
    ├── QUICK_START.md                 # Quick start guide
    ├── .gitignore                     # Project-specific git ignore
    ├── src/                           # Source code
    ├── include/                       # Header files
    ├── docs/                          # Documentation
    ├── tests/                         # Test files
    ├── examples/                      # Example programs
    └── build/                         # Build output (git-ignored)
```

## Getting Started

### For the Web Page
Simply open `index.html` in a web browser or visit the GitHub Pages URL.

The Service Products page includes a schematic for each package. Animated GIFs
have matching static SVGs for visitors who prefer reduced motion. Regenerate the
schematics and animations by running `python generate_analysis_icons.py` from
`logo_generator/`; publish both files when updating an animated icon.

### For T3FEM v0
See the [t3fem_v0/README.md](t3fem_v0/README.md) file for build instructions and usage.

## Contributing

Please ensure all contributions follow the coding standards and include appropriate documentation.

## License

This project is licensed under the GNU General Public License v3.0 - see the [LICENSE](LICENSE) file for details.
