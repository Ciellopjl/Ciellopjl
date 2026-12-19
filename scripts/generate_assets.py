#!/usr/bin/env python3
"""Gera os visuais do README do perfil (tema Overframe).

Uso: python scripts/generate_assets.py
Saída: assets/generated/{banner,orbit,stats,stack,projects}.svg

Os SVGs são gerados a partir dos dados abaixo, sem depender de
serviços externos. O workflow .github/workflows/generate-assets.yml
roda este script em todo push relevante e uma vez por semana, para
os visuais nunca ficarem desatualizados.

Tema Overframe (aproximações visuais de overframe.com.br):
fundo preto puro #000000, cartões #0B0B0B a #111111,
borda #1F1F1F a #2E2E2E, texto #FFFFFF, texto secundário #A1A1AA,
vermelho vivo #FF0000 como único acento principal e prata em
gradiente #E5E7EB -> #C0C0C0 -> #9CA3AF no nome. Sem verde.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "assets" / "generated"

# --- Tema Overframe ---
BG = "#000000"
CARD_BG = "#0A0A0A"  # bg_color do cartão de estatísticas
CARD_2 = "#111111"
BORDER = "#1F1F1F"
BORDER_2 = "#2E2E2E"  # border_color do cartão de estatísticas
TEXT = "#FFFFFF"  # text_color
MUTED = "#A1A1AA"
RED = "#FF0000"  # title_color, icon_color e ring_color
SILVER = ("#E5E7EB", "#C0C0C0", "#9CA3AF")
FONT = "Arial, Helvetica, sans-serif"


def escape(value):
    return (
        str(value)
        .replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


def banner_svg():
    parts = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="400" viewBox="0 0 1200 400" role="img" aria-label="OVERFRAME — CIELLO VICTOR — Desenvolvedor Full Stack">',
        "  <title>OVERFRAME — CIELLO VICTOR — Desenvolvedor Full Stack</title>",
        "  <defs>",
        '    <radialGradient id="bgGlow" cx="50%" cy="50%" r="50%">',
        '      <stop offset="0%" stop-color="#0A0A0A" />',
        '      <stop offset="100%" stop-color="#000000" />',
        "    </radialGradient>",
        '    <linearGradient id="silver" x1="0%" y1="0%" x2="0%" y2="100%">',
        '      <stop offset="0%" stop-color="#FFFFFF" />',
        '      <stop offset="55%" stop-color="#C0C0C0" />',
        '      <stop offset="100%" stop-color="#8A8A8A" />',
        "    </linearGradient>",
        "  </defs>",
        '  <rect width="1200" height="400" fill="#000000" />',
        '  <rect width="1200" height="400" fill="url(#bgGlow)" />',
        '  <rect x="1" y="1" width="1198" height="398" fill="none" stroke="#2E2E2E" stroke-width="2" />',
        '  <text x="72" y="116" font-family="Arial, Helvetica, sans-serif" font-size="28" font-weight="bold" letter-spacing="8" fill="#FF0000">OVERFRAME — DESENVOLVEDOR FULL STACK</text>',
        '  <text x="72" y="214" font-family="Arial, Helvetica, sans-serif" font-size="92" font-weight="bold" fill="url(#silver)">CIELLO VICTOR</text>',
        '  <text x="72" y="258" font-family="Arial, Helvetica, sans-serif" font-size="25" fill="#FFFFFF">Desenvolvedor Full Stack — projetos reais, do front ao back,</text>',
        '  <text x="72" y="290" font-family="Arial, Helvetica, sans-serif" font-size="25" fill="#FFFFFF">feitos para funcionar e escalar.</text>',
        '  <text x="72" y="340" font-family="Arial, Helvetica, sans-serif" font-size="21" letter-spacing="2" fill="#C0C0C0">Next.js • React • TypeScript • Node.js • PostgreSQL • Prisma • Tailwind CSS</text>',
        '  <rect x="72" y="364" width="120" height="6" fill="#FF0000" />',
        "</svg>",
    ]
    return "\n".join(parts) + "\n"


# --- Banner orbital ---
# Os 7 projetos giram devagar em 3 órbitas elípticas ao redor do nome
# (SMIL animateMotion, rotate="0" para os rótulos ficarem na horizontal).
# (nome, órbita, duração da volta, início, largura do rótulo, destaque)
ORBIT_PROJECTS = [
    ("ciello-dev", "orb-outer", "72s", "0s", 132, False),
    ("plataforma-enem", "orb-outer", "72s", "-24s", 168, False),
    ("silva-cilios", "orb-outer", "72s", "-48s", 138, False),
    ("Ducklab", "orb-middle", "56s", "-14s", 108, True),
    ("portofitsertao", "orb-middle", "56s", "-42s", 150, False),
    ("ConverteAqui", "orb-inner", "40s", "-10s", 148, True),
    ("fila--med", "orb-inner", "40s", "-30s", 118, False),
]

ORBIT_PATHS = {
    "orb-outer": "M100,205 a500,140 0 1,0 1000,0 a500,140 0 1,0 -1000,0",
    "orb-middle": "M200,205 a400,110 0 1,0 800,0 a400,110 0 1,0 -800,0",
    "orb-inner": "M305,205 a295,82 0 1,0 590,0 a295,82 0 1,0 -590,0",
}


def orbit_svg():
    parts = [
        '<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="1200" height="500" viewBox="0 0 1200 500" role="img" aria-label="Banner orbital Overframe — CIELLO VICTOR, Desenvolvedor Full Stack">',
        "  <title>OVERFRAME — CIELLO VICTOR — Desenvolvedor Full Stack</title>",
        "  <defs>",
        '    <radialGradient id="bgGlow" cx="50%" cy="41%" r="65%">',
        '      <stop offset="0%" stop-color="#0A0A0A" />',
        '      <stop offset="55%" stop-color="#050505" />',
        '      <stop offset="100%" stop-color="#000000" />',
        "    </radialGradient>",
        '    <linearGradient id="silver" x1="0%" y1="0%" x2="0%" y2="100%">',
        '      <stop offset="0%" stop-color="#FFFFFF" />',
        '      <stop offset="55%" stop-color="#C0C0C0" />',
        '      <stop offset="100%" stop-color="#8A8A8A" />',
        "    </linearGradient>",
    ]
    for orbit_id, d in ORBIT_PATHS.items():
        parts.append(f'    <path id="{orbit_id}" d="{d}" fill="none" />')
    parts += [
        "  </defs>",
        '  <rect width="1200" height="500" fill="#000000" />',
        '  <rect width="1200" height="500" fill="url(#bgGlow)" />',
        '  <rect x="1" y="1" width="1198" height="498" fill="none" stroke="#2E2E2E" stroke-width="2" />',
        '  <g fill="#C0C0C0">',
        '    <circle cx="90" cy="90" r="2" opacity="0.6" />',
        '    <circle cx="1120" cy="80" r="2" opacity="0.5" />',
        '    <circle cx="1080" cy="430" r="2" opacity="0.45" />',
        '    <circle cx="120" cy="440" r="2" opacity="0.5" />',
        '    <circle cx="600" cy="30" r="1.5" opacity="0.4" />',
        "  </g>",
        '  <g fill="none" stroke-width="1.5">',
        '    <use href="#orb-outer" stroke="#2E2E2E" />',
        '    <use href="#orb-middle" stroke="#232323" />',
        '    <use href="#orb-inner" stroke="#FF0000" stroke-opacity="0.35" />',
        "  </g>",
    ]
    for name, orbit, dur, begin, width, highlight in ORBIT_PROJECTS:
        stroke = RED if highlight else SILVER[1]
        opacity = "0.8" if highlight else "0.7"
        text_fill = "#FFFFFF" if highlight else "#E5E7EB"
        parts += [
            "  <g>",
            f'    <animateMotion dur="{dur}" repeatCount="indefinite" rotate="0" begin="{begin}"><mpath href="#{orbit}" /></animateMotion>',
            f'    <rect x="{-width // 2}" y="-15" width="{width}" height="30" rx="15" fill="#0A0A0A" stroke="{stroke}" stroke-opacity="{opacity}" />',
            f'    <circle cx="{-width // 2 + 16}" cy="0" r="4" fill="#FF0000" />',
            f'    <text x="8" y="5" text-anchor="middle" font-family="{FONT}" font-size="15" font-weight="bold" fill="{text_fill}">{escape(name)}</text>',
            "  </g>",
        ]
    parts += [
        '  <text x="600" y="46" text-anchor="middle" font-family="Arial, Helvetica, sans-serif" font-size="18" font-weight="bold" letter-spacing="6" fill="#FF0000">OVERFRAME — DESENVOLVEDOR FULL STACK</text>',
        '  <text x="600" y="224" text-anchor="middle" font-family="Arial, Helvetica, sans-serif" font-size="70" font-weight="bold" letter-spacing="4" fill="url(#silver)">CIELLO VICTOR</text>',
        '  <text x="600" y="372" text-anchor="middle" font-family="Arial, Helvetica, sans-serif" font-size="23" fill="#E5E7EB">Desenvolvedor Full Stack — projetos reais, do front ao back,</text>',
        '  <text x="600" y="402" text-anchor="middle" font-family="Arial, Helvetica, sans-serif" font-size="23" fill="#E5E7EB">feitos para funcionar e escalar.</text>',
        '  <text x="600" y="448" text-anchor="middle" font-family="Arial, Helvetica, sans-serif" font-size="18" letter-spacing="2" fill="#C0C0C0">Next.js • React • TypeScript • Node.js • PostgreSQL • Prisma • Tailwind CSS</text>',
        '  <rect x="540" y="474" width="120" height="6" fill="#FF0000" />',
        "</svg>",
    ]
    return "\n".join(parts) + "\n"


def stats_svg():
    stats = {
        "commits": 32,
        "repos": 17,
        "followers": 0,
        "following": 0,
        "stars": 0,
    }
    parts = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="480" height="200" viewBox="0 0 480 200" role="img" aria-label="Estatísticas do perfil">',
        "  <title>Estatísticas do perfil</title>",
        '  <rect width="480" height="200" rx="12" fill="#0A0A0A" stroke="#1F1F1F" stroke-width="1" />',
        '  <text x="36" y="48" font-family="Arial, Helvetica, sans-serif" font-size="20" font-weight="bold" fill="#FFFFFF">Estatísticas do perfil</text>',
        f'  <text x="36" y="112" font-family="Arial, Helvetica, sans-serif" font-size="36" font-weight="bold" fill="#FFFFFF">{stats["commits"]}</text>',
        f'  <text x="36" y="144" font-family="Arial, Helvetica, sans-serif" font-size="16" fill="#A1A1AA">Commits</text>',
        f'  <text x="240" y="112" font-family="Arial, Helvetica, sans-serif" font-size="36" font-weight="bold" fill="#FFFFFF">{stats["repos"]}</text>',
        f'  <text x="240" y="144" font-family="Arial, Helvetica, sans-serif" font-size="16" fill="#A1A1AA">Repositórios</text>',
        f'  <text x="36" y="188" font-family="Arial, Helvetica, sans-serif" font-size="16" fill="#A1A1AA">Seguidores: {stats["followers"]} • Seguindo: {stats["following"]} • Stars: {stats["stars"]}</text>',
        "</svg>",
    ]
    return "\n".join(parts) + "\n"


def stack_svg():
    # Altura 300: título + 3 fileiras de pílulas (passo 60, pílula de 40px)
    # com 44px de margem abaixo da última fileira (Tailwind CSS).
    stack = [
        ("Next.js", "React", "TypeScript"),
        ("Node.js", "PostgreSQL", "Prisma"),
        ("Tailwind CSS", "", ""),
    ]
    parts = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="760" height="300" viewBox="0 0 760 300" role="img" aria-label="Stack principal">',
        "  <title>Stack principal</title>",
        '  <rect width="760" height="300" rx="12" fill="#0A0A0A" stroke="#1F1F1F" stroke-width="1" />',
        '  <text x="36" y="48" font-family="Arial, Helvetica, sans-serif" font-size="20" font-weight="bold" fill="#FFFFFF">Stack principal</text>',
    ]
    y = 96
    for row in stack:
        x = 36
        for item in row:
            if item:
                width = 36 + len(item) * 10
                parts.append(
                    f'  <g><rect x="{x}" y="{y}" width="{width}" height="40" rx="20" fill="#111111" stroke="#2E2E2E" stroke-width="1" />'
                    f'<text x="{x + 18}" y="{y + 26}" font-family="Arial, Helvetica, sans-serif" font-size="16" fill="#E5E7EB">{escape(item)}</text></g>'
                )
                x += width + 16
        y += 60
    parts.append("</svg>")
    return "\n".join(parts) + "\n"


def projects_svg():
    # Altura 480: título + 7 projetos, um por linha (passo 56: nome e
    # descrição com folga), com 38px de margem abaixo do último projeto.
    repos = [
        ("ciello-dev", "Site institucional da Overframe", "Next.js"),
        ("plataforma-enem", "Plataforma de preparação para o ENEM", "Next.js"),
        ("silva-cilios", "Site de agendamentos para estúdio de cílios", "React"),
        ("Ducklab", "Laboratório de software e projetos digitais", "Next.js"),
        ("portofitsertao", "Portfólio de projetos do Sertão", "React"),
        ("ConverteAqui", "Conversor de unidades online", "TypeScript"),
        ("fila--med", "Sistema de gestão de filas para clínicas", "Node.js"),
    ]
    parts = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="760" height="480" viewBox="0 0 760 480" role="img" aria-label="Projetos em destaque">',
        "  <title>Projetos em destaque</title>",
        '  <rect width="760" height="480" rx="12" fill="#0A0A0A" stroke="#1F1F1F" stroke-width="1" />',
        '  <text x="36" y="48" font-family="Arial, Helvetica, sans-serif" font-size="20" font-weight="bold" fill="#FFFFFF">Projetos em destaque</text>',
    ]
    y = 84
    for name, description, tech in repos:
        parts.append(
            f'  <text x="36" y="{y}" font-family="Arial, Helvetica, sans-serif" font-size="16" font-weight="bold" fill="#FFFFFF">{escape(name)}</text>'
            f'<text x="36" y="{y + 22}" font-family="Arial, Helvetica, sans-serif" font-size="14" fill="#A1A1AA">{escape(description)} — {escape(tech)}</text>'
        )
        y += 56
    parts.append("</svg>")
    return "\n".join(parts) + "\n"


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    generators = {
        "banner.svg": banner_svg,
        "orbit.svg": orbit_svg,
        "stats.svg": lambda: stats_svg(),
        "stack.svg": stack_svg,
        "projects.svg": projects_svg,
    }
    for name, fn in generators.items():
        path = OUT_DIR / name
        path.write_text(fn(), encoding="utf-8")
        print(f"Gerado {path}")


if __name__ == "__main__":
    main()
