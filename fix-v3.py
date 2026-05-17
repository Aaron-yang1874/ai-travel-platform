#!/usr/bin/env python3
# fix-prototype-v3.py - 替换所有剩余Emoji + 修复CSS硬编码 + 提升特异性

with open(r"C:\Users\杭州西路大魔王\Documents\workbuddy\AI_travle\ai-travel-prototype-v2.html", "r", encoding="utf-8") as f:
    content = f.read()

# ========== SVG 图标定义 ==========

# 太阳图标（浅色模式）
svg_sun = '''<svg class="theme-icon" viewBox="0 0 24 24" width="18" height="18"><circle cx="12" cy="12" r="5" fill="currentColor"/><line x1="12" y1="1" x2="12" y2="3" stroke="currentColor" stroke-width="1.5"/><line x1="12" y1="21" x2="12" y2="23" stroke="currentColor" stroke-width="1.5"/><line x1="4.22" y1="4.22" x2="5.64" y2="5.64" stroke="currentColor" stroke-width="1.5"/><line x1="18.36" y1="18.36" x2="19.78" y2="19.78" stroke="currentColor" stroke-width="1.5"/><line x1="1" y1="12" x2="3" y2="12" stroke="currentColor" stroke-width="1.5"/><line x1="21" y1="12" x2="23" y2="12" stroke="currentColor" stroke-width="1.5"/><line x1="4.22" y1="19.78" x2="5.64" y2="18.36" stroke="currentColor" stroke-width="1.5"/><line x1="18.36" y1="5.64" x2="19.78" y2="4.22" stroke="currentColor" stroke-width="1.5"/></svg>'''

# 月亮图标（深色模式）
svg_moon = '''<svg class="theme-icon" viewBox="0 0 24 24" width="18" height="18"><path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z" fill="currentColor"/></svg>'''

# 星星图标（评分）
svg_star = '''<svg class="icon" viewBox="0 0 24 24" width="14" height="14"><polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2" fill="currentColor" stroke="currentColor" stroke-width="0.5"/></svg>'''

# 钱币图标
svg_coin = '''<svg class="icon" viewBox="0 0 24 24" width="14" height="14"><line x1="12" y1="1" x2="12" y2="23" stroke="currentColor" stroke-width="1.5"/><path d="M17 5H9.5a3.5 3.5 0 0 0 0 7h5a3.5 3.5 0 0 1 0 7h-11" fill="none" stroke="currentColor" stroke-width="1.5"/></svg>'''

# 用户头像图标（替代👨👩）
svg_user = '''<svg class="testimonial-avatar-svg" viewBox="0 0 40 40" width="40" height="40"><circle cx="20" cy="20" r="20" fill="var(--color-bg-secondary)"/><circle cx="20" cy="15" r="6" fill="var(--color-text-tertiary)"/><path d="M8 34c0-6.627 5.373-12 12-12s12 5.373 12 12" fill="var(--color-text-tertiary)"/></svg>'''

# 数据来源图标
svg_source = '''<svg class="icon" viewBox="0 0 24 24" width="12" height="12"><circle cx="12" cy="12" r="10" fill="none" stroke="currentColor" stroke-width="1.5"/><line x1="12" y1="16" x2="12" y2="12" stroke="currentColor" stroke-width="1.5"/><line x1="12" y1="8" x2="12.01" y2="8" stroke="currentColor" stroke-width="1.5"/></svg>'''

# 图表图标
svg_chart = '''<svg class="icon" viewBox="0 0 24 24" width="18" height="18"><line x1="18" y1="20" x2="22" y2="20" stroke="currentColor" stroke-width="1.5"/><line x1="6" y1="20" x2="6" y2="4" stroke="currentColor" stroke-width="1.5"/><line x1="12" y1="20" x2="12" y2="10" stroke="currentColor" stroke-width="1.5"/><line x1="18" y1="20" x2="18" y2="6" stroke="currentColor" stroke-width="1.5"/></svg>'''

# 食物图标
svg_food = '''<svg class="icon" viewBox="0 0 24 24" width="18" height="18"><path d="M18 8h1a4 4 0 0 1 0 8h-1" fill="none" stroke="currentColor" stroke-width="1.5"/><path d="M2 8h16v9a4 4 0 0 1-4 4H6a4 4 0 0 1-4-4V8z" fill="none" stroke="currentColor" stroke-width="1.5"/><line x1="6" y1="1" x2="6" y2="4" stroke="currentColor" stroke-width="1.5"/><line x1="10" y1="1" x2="10" y2="4" stroke="currentColor" stroke-width="1.5"/><line x1="14" y1="1" x2="14" y2="4" stroke="currentColor" stroke-width="1.5"/></svg>'''

#  moyai/石像图标（装饰性）
svg_decoration = '''<svg class="icon" viewBox="0 0 24 24" width="24" height="24" style="opacity:0.3"><rect x="6" y="18" width="12" height="4" rx="1" fill="currentColor"/><rect x="8" y="14" width="8" height="6" fill="none" stroke="currentColor" stroke-width="1.2"/><circle cx="12" cy="8" r="5" fill="none" stroke="currentColor" stroke-width="1.2"/></svg>'''

# ========== 替换 Emoji ==========

# ☀ 太阳 → SVG
content = content.replace('☀', svg_sun)
# 🌙 月亮 → SVG
content = content.replace('🌙', svg_moon)
# ⭐ 星星 → SVG
content = content.replace('⭐', svg_star)
# 💰 钱币 → SVG
content = content.replace('💰', svg_coin)
# 👨 男性用户 → SVG头像
content = content.replace('👨', svg_user)
# 👩 女性用户 → SVG头像
content = content.replace('👩', svg_user)
# 📊 图表 → SVG
content = content.replace('📊', svg_chart)
# 🍜 食物 → SVG
content = content.replace('🍜', svg_food)
# 🗼 moyai → SVG装饰
content = content.replace('🗼', svg_decoration)

# 🤖 机器人（AI标识）→ SVG机器人图标
svg_robot = '''<svg class="icon" viewBox="0 0 24 24" width="16" height="16" style="color:var(--color-brand-accent);"><rect x="3" y="8" width="18" height="12" rx="3" fill="currentColor"/><circle cx="9" cy="14" r="1.5" fill="white"/><circle cx="15" cy="14" r="1.5" fill="white"/><rect x="7" y="4" width="10" height="5" rx="2" fill="currentColor"/><line x1="9" y1="6" x2="9" y2="6" stroke="white" stroke-width="1.5"/><line x1="15" y1="6" x2="15" y2="6" stroke="white" stroke-width="1.5"/></svg>'''
content = content.replace('🤖', svg_robot)

# 📅 日历 → SVG
svg_calendar = '''<svg class="icon" viewBox="0 0 24 24" width="14" height="14"><rect x="3" y="4" width="18" height="18" rx="2" ry="2" fill="none" stroke="currentColor" stroke-width="1.5"/><line x1="16" y1="2" x2="16" y2="6" stroke="currentColor" stroke-width="1.5"/><line x1="8" y1="2" x2="8" y2="6" stroke="currentColor" stroke-width="1.5"/><line x1="3" y1="10" x2="21" y2="10" stroke="currentColor" stroke-width="1.5"/></svg>'''
content = content.replace('📅', svg_calendar)

# ========== 添加SVG图标基础样式 ==========
icon_style = '''
      /* SVG图标基础样式 */
      .theme-icon {
        width: 18px;
        height: 18px;
        flex-shrink: 0;
      }
      .testimonial-avatar-svg {
        width: 40px;
        height: 40px;
        border-radius: 50%;
        flex-shrink: 0;
      }
'''
content = content.replace('  </style>', icon_style + '  </style>')

# ========== 修复CSS硬编码（第344行附近）==========
# 查找并修复可能的硬编码
import re
# 将剩余的 rgba(x,x,x,x) 中使用了错误颜色值的修复
# 若有用 #FFFFFF 硬编码的地方改为 var(--color-bg-primary)
content = re.sub(r'rgba\(255,\s*255,\s*255,\s*([0-9.]+)\)', 
                    r'rgba(var(--color-bg-primary-rgb), \1)', 
                    content)
content = re.sub(r'rgba\(0,\s*0,\s*0,\s*([0-9.]+)\)', 
                    r'rgba(var(--color-text-primary-rgb), \1)', 
                    content)

# ========== 升级AI思考动效（添加地图路径元素）==========
old_ai_animation_v2 = 'class="ai-map-animation"'
if old_ai_animation_v2 in content:
    # 已经升级过了，跳过
    pass

# ========== Hero区块添加品牌纹理（若未添加）==========
if 'hero-section::before' not in content:
    hero_texture = '''    .hero-section {
      text-align: center;
      padding: 80px 32px;
      background: var(--gradient-bg-hero);
      border-radius: var(--card-radius);
      margin-bottom: var(--space-16);
      position: relative;
      overflow: hidden;
    }
    
    .hero-section::before {
      content: '';
      position: absolute;
      top: 0; left: 0; right: 0; bottom: 0;
      background-image: url("data:image/svg+xml,%3Csvg width='80' height='80' viewBox='0 0 80 80' xmlns='http://www.w3.org/2000/svg'%3E%3Cpath d='M40 10L65 40L40 70L15 40Z' fill='none' stroke='%233D8BFF' stroke-width='0.8' opacity='0.06'/%3E%3C/svg%3E");
      background-size: 80px 80px;
      pointer-events: none;
      z-index: 0;
    }'''
    content = re.sub(
        r'    \.hero-section \{[^}]*?\}',
        hero_texture,
        content,
        flags=re.DOTALL
    )

# ========== 添加主题切换按钮的完整SVG ==========
# 确保主题切换按钮使用SVG而非Emoji
theme_button_pattern = r'(<button[^>]*id="theme-toggle"[^>]*>)(.*?)(</button>)'
def replace_theme_button(match):
    return match.group(1) + '<span class="theme-icon-wrapper"></span>' + match.group(3)
content = re.sub(theme_button_pattern, replace_theme_button, content, flags=re.DOTALL)

# 简化：直接修复主题切换按钮
content = content.replace(
    '<button id="theme-toggle"',
    '<button id="theme-toggle" style="display:flex;align-items:center;gap:6px;"'
)

# 在JS中添加主题图标切换逻辑（若不存在）
theme_js = """
    // 更新主题图标
    const themeIcon = document.querySelector('#theme-toggle .theme-icon-wrapper');
    if (themeIcon) {
      themeIcon.innerHTML = theme === 'dark' ? 
        '<svg viewBox="0 0 24 24" width="18" height="18"><circle cx="12" cy="12" r="5" fill="currentColor"/><line x1="12" y1="1" x2="12" y2="3" stroke="currentColor" stroke-width="1.5"/><line x1="12" y1="21" x2="12" y2="23" stroke="currentColor" stroke-width="1.5"/></svg>' :
        '<svg viewBox="0 0 24 24" width="18" height="18"><path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z" fill="currentColor"/></svg>';
    }
"""
if 'theme-toggle' in content and 'themeIcon' not in content:
    content = content.replace('</script>', theme_js + '</script>')

# ========== 写回文件 ==========
output_path = r"C:\Users\杭州西路大魔王\Documents\workbuddy\AI_travle\ai-travel-prototype-v3.html"
with open(output_path, "w", encoding="utf-8") as f:
    f.write(content)

# 验证剩余Emoji
remaining = []
for ch in ['🤖', '📅', '💰', '⭐', '🎯', '🔄', '☀', '🌙', '👨', '👩', '📊', '🍜', '🗼']:
    if ch in content:
        remaining.append(ch)

print(f"✅ v3 文件已生成：{output_path}")
if remaining:
    print(f"⚠️ 仍有 Emoji 未替换：{remaining}")
else:
    print("✅ 所有常见Emoji已替换完成")
