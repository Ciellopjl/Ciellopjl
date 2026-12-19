#!/usr/bin/env python3
"""Gera os visuais do README do perfil (tema Overframe).

Uso: python scripts/generate_assets.py

Saida: assets/generated/{banner,stats,stack,projects}.svg

Os SVGs sao gerados a partir dos dados abaixo, sem depender de
servicos externos. O workflow .github/workflows/generate-assets.yml
roda este script em todo push relevante e uma vez por semana, para
os visuais nunca ficarem desatualizados.

Tema Overframe (aproximacoes visuais de overframe.com.br):
  fundo preto puro #000000, cartoes #0B0B0B a #111111,
  borda #1F1F1F a #2E2E2E, texto #FFFFFF, texto secundario #A1A1AA,
  vermelho vivo #FF0000 como unico acento principal e prata em
  gradiente #E5E7EB -> #C0C0C0 -> #9CA3AF no nome. Sem verde.
"""

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "assets" / "generated"

# --- Tema Overframe ---
BG = "#000000"
CARD_BG = "#0A0A0A"  # bg_color do cartao de estatisticas
CARD_2 = "#111111"
BORDER = "#1F1F1F"
BORDER_2 = "#2E2E2E"  # border_color do cartao de estatisticas
TEXT = "#FFFFFF"  # text_color
MUTED = "#A1A1AA"
RED = "#FF0000"  # title_color, icon_color e ring_color
SILVER = ("#E5E7EB", "#C0C0C0", "#9CA3AF")
FONT = "Arial, Helvetica, sans-serif"

STACK = [
    "Next.js",
    "React",
    "TypeScript",
    "Node.js",
    "PostgreSQL",
    "Prisma",
    "Tailwind CSS",
]

# (numero, nome, descricao curta, dominio da demonstracao)
PROJECTS = [
    ("01", "ciello-dev", "Portfólio pessoal, com painel de administração.", "ciello-dev.vercel.app"),
    ("02", "plataforma-enem", "Preparação para o ENEM, com Tutor IA.", "plataforma-enem-lyart.vercel.app"),
    ("03", "silva-cilios", "Estúdio de cílios, com agendamento.", "www.silvacilios.com.br"),
    ("04", "Ducklab", "Ducklab Studio, SaaS com IA.", "ducklab-bice.vercel.app"),
    ("05", "portofitsertao", "SaaS para academia, com PIX e IA.", "portofitsertao.vercel.app"),
    ("06", "ConverteAqui", "Conversor de vídeo para MP3.", "converteaqui.vercel.app"),
    ("07", "fila--med", "Gestão de filas para clínicas.", "fila-med.vercel.app"),
]

# Numeros conferidos no perfil em 19/12/2026. Atualize aqui se mudarem.
STATS = [
    ("18", "Repositórios"),
    ("17", "Projetos"),
    ("07", "Em destaque"),
    ("708", "Contribuições no último ano"),
]


def _svg_open(width, height):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" '
        f'height="{height}" viewBox="0 0 {width} {height}" '
        f'font-family="{FONT}">'
    )


def banner_svg():
    s0, s1, s2 = SILVER
    return "\n".join([
        _svg_open(1200, 320),
        "  <defs>",
        '    <linearGradient id="silver" x1="0" y1="0" x2="1" y2="0">',
        f'      <stop offset="0" stop-color="{s0}"/>',
        f'      <stop offset="0.5" stop-color="{s1}"/>',
        f'      <stop offset="1" stop-color="{s2}"/>',
        "    </linearGradient>",
        "  </defs>",
        f'  <rect width="1200" height="320" fill="{BG}"/>',
        f'  <rect x="1.5" y="1.5" width="1197" height="317" fill="none" stroke="{BORDER_2}" stroke-width="3"/>',
        f'  <rect x="72" y="64" width="8" height="120" fill="{RED}"/>',
        f'  <text x="104" y="92" font-size="20" font-weight="bold" letter-spacing="6" fill="{RED}">OVERFRAME — DESENVOLVEDOR FULL STACK</text>',
        '  <text x="102" y="168" font-size="76" font-weight="bold" letter-spacing="2" fill="url(#silver)">CIELLO VICTOR</text>',
        f'  <text x="104" y="216" font-size="24" fill="{TEXT}">Desenvolvedor Full Stack — projetos reais, do front ao back,</text>',
        f'  <text x="104" y="248" font-size="24" fill="{TEXT}">feitos para funcionar e escalar.</text>',
        f'  <text x="104" y="288" font-size="18" fill="{MUTED}">Next.js • React • TypeScript • Node.js • PostgreSQL • Prisma • Tailwind CSS</text>',
        f'  <rect x="72" y="304" width="120" height="6" fill="{RED}"/>',
        "</svg>",
        "",
    ])


def stats_svg():
    parts = [
        _svg_open(1200, 180),
        f'  <rect width="1200" height="180" fill="{CARD_BG}"/>',
        f'  <rect x="1.5" y="1.5" width="1197" height="177" fill="none" stroke="{BORDER_2}" stroke-width="3"/>',
        f'  <rect x="0" y="0" width="1200" height="6" fill="{RED}"/>',
    ]
    centers = [150, 450, 750, 1050]
    for x in (300, 600, 900):
        parts.append(f'  <line x1="{x}" y1="36" x2="{x}" y2="144" stroke="{BORDER_2}" stroke-width="2"/>')
    for (value, label), cx in zip(STATS, centers):
        parts.append(f'  <text x="{cx}" y="92" font-size="56" font-weight="bold" text-anchor="middle" fill="{RED}">{value}</text>')
        parts.append(f'  <text x="{cx}" y="132" font-size="20" text-anchor="middle" fill="{TEXT}">{label}</text>')
    parts.append("</svg>")
    parts.append("")
    return "\n".join(parts)


def stack_svg():
    # Largura de cada chip: texto + ponto vermelho + margens.
    widths = {"Next.js": 180, "React": 160, "TypeScript": 210, "Node.js": 180,
              "PostgreSQL": 220, "Prisma": 170, "Tailwind CSS": 240}
    rows = [["Next.js", "React", "TypeScript", "Node.js"],
            ["PostgreSQL", "Prisma", "Tailwind CSS"]]
    parts = [
        _svg_open(1200, 300),
        f'  <rect width="1200" height="300" fill="{BG}"/>',
        f'  <rect x="1.5" y="1.5" width="1197" height="297" fill="none" stroke="{BORDER_2}" stroke-width="3"/>',
        f'  <text x="72" y="64" font-size="28" font-weight="bold" letter-spacing="6" fill="{RED}">STACK</text>',
    ]
    for row_i, row in enumerate(rows):
        y = 110 + row_i * 84
        x = 72
        for name in row:
            w = widths[name]
            parts.append(f'  <rect x="{x}" y="{y}" width="{w}" height="64" rx="12" fill="{CARD_2}" stroke="{BORDER_2}" stroke-width="2"/>')
            parts.append(f'  <circle cx="{x + 28}" cy="{y + 32}" r="7" fill="{RED}"/>')
            parts.append(f'  <text x="{x + 48}" y="{y + 41}" font-size="24" font-weight="bold" fill="{TEXT}">{name}</text>')
            x += w + 24
    parts.append(f'  <text x="72" y="280" font-size="20" fill="{MUTED}">SaaS • E-commerce • Sistemas web</text>')
    parts.append("</svg>")
    parts.append("")
    return "\n".join(parts)


def projects_svg():
    parts = [
        _svg_open(1200, 560),
        f'  <rect width="1200" height="560" fill="{BG}"/>',
        f'  <rect x="1.5" y="1.5" width="1197" height="557" fill="none" stroke="{BORDER_2}" stroke-width="3"/>',
        f'  <text x="72" y="64" font-size="28" font-weight="bold" letter-spacing="6" fill="{RED}">PROJETOS EM DESTAQUE</text>',
    ]
    y = 110
    for number, name, desc, demo in PROJECTS:
        desc_x = 128 + len(name) * 15 + 24
        parts.append(f'  <text x="72" y="{y}" font-size="24" font-weight="bold" fill="{RED}">{number}</text>')
        parts.append(f'  <text x="128" y="{y}" font-size="26" font-weight="bold" fill="{TEXT}">{name}</text>')
        parts.append(f'  <text x="{desc_x}" y="{y}" font-size="20" fill="{MUTED}">— {desc}</text>')
        parts.append(f'  <text x="1128" y="{y}" font-size="18" text-anchor="end" fill="{TEXT}">{demo}</text>')
        if number != "07":
            parts.append(f'  <line x1="72" y1="{y + 22}" x2="1128" y2="{y + 22}" stroke="{BORDER}" stroke-width="2"/>')
        y += 62
    parts.append("</svg>")
    parts.append("")
    return "\n".join(parts)


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    files = {
        "banner.svg": banner_svg(),
        "stats.svg": stats_svg(),
        "stack.svg": stack_svg(),
        "projects.svg": projects_svg(),
    }
    for name, content in files.items():
        path = OUT_DIR / name
        path.write_text(content, encoding="utf-8")
        print(f"gerado: {path}")


if __name__ == "__main__":
    main()
