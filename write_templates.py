icons = """{% macro icon(name, size=20) -%}
<svg class="icon" width="{{ size }}" height="{{ size }}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
{% if name == 'cap' %}<polygon points="12 2 2 7 12 12 22 7 12 2"/><path d="M6 10v6c3 3 9 3 12 0v-6"/><line x1="22" y1="7" x2="22" y2="13"/>
{% elif name == 'grid' %}<rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="14" y="14" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/>
{% elif name == 'search' %}<circle cx="11" cy="11" r="8"/><line x1="21" y1="21" x2="16.65" y2="16.65"/>
{% elif name == 'blood' %}<path d="M12 2.69l5.66 5.66a8 8 0 1 1-11.31 0z"/>
{% elif name == 'bell' %}<path d="M18 8A6 6 0 0 0 6 8c0 7-3 9-3 9h18s-3-2-3-9"/><path d="M13.73 21a2 2 0 0 1-3.46 0"/>
{% elif name == 'bag' %}<path d="M6 2L3 6v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2V6l-3-4z"/><line x1="3" y1="6" x2="21" y2="6"/><path d="M16 10a4 4 0 0 1-8 0"/>
{% elif name == 'shield' %}<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/>
{% elif name == 'user' %}<path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"/><circle cx="12" cy="7" r="4"/>
{% elif name == 'users' %}<path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M23 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/>
{% elif name == 'logout' %}<path d="M9 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h4"/><polyline points="16 17 21 12 16 7"/><line x1="21" y1="12" x2="9" y2="12"/>
{% elif name == 'pin' %}<path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"/><circle cx="12" cy="10" r="3"/>
{% elif name == 'calendar' %}<rect x="3" y="4" width="18" height="18" rx="2"/><line x1="16" y1="2" x2="16" y2="6"/><line x1="8" y1="2" x2="8" y2="6"/><line x1="3" y1="10" x2="21" y2="10"/>
{% elif name == 'check' %}<polyline points="20 6 9 17 4 12"/>
{% elif name == 'trash' %}<polyline points="3 6 5 6 21 6"/><path d="M19 6l-1 14a2 2 0 0 1-2 2H8a2 2 0 0 1-2-2L5 6"/><path d="M10 11v6"/><path d="M14 11v6"/><path d="M9 6V4a1 1 0 0 1 1-1h4a1 1 0 0 1 1 1v2"/>
{% elif name == 'plus' %}<line x1="12" y1="5" x2="12" y2="19"/><line x1="5" y1="12" x2="19" y2="12"/>
{% elif name == 'mail' %}<path d="M4 4h16c1.1 0 2 .9 2 2v12c0 1.1-.9 2-2 2H4c-1.1 0-2-.9-2-2V6c0-1.1.9-2 2-2z"/><polyline points="22,6 12,13 2,6"/>
{% elif name == 'upload' %}<path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="17 8 12 3 7 8"/><line x1="12" y1="3" x2="12" y2="15"/>
{% elif name == 'tag' %}<path d="M20.59 13.41l-7.17 7.17a2 2 0 0 1-2.83 0L2 12V2h10l8.59 8.59a2 2 0 0 1 0 2.82z"/><line x1="7" y1="7" x2="7.01" y2="7"/>
{% elif name == 'arrow' %}<line x1="5" y1="12" x2="19" y2="12"/><polyline points="12 5 19 12 12 19"/>
{% elif name == 'clock' %}<circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/>
{% elif name == 'star' %}<polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"/>
{% elif name == 'heart' %}<path d="M20.84 4.61a5.5 5.5 0 0 0-7.78 0L12 5.67l-1.06-1.06a5.5 5.5 0 0 0-7.78 7.78l1.06 1.06L12 21.23l7.78-7.78 1.06-1.06a5.5 5.5 0 0 0 0-7.78z"/>
{% elif name == 'card' %}<rect x="2" y="5" width="20" height="14" rx="2"/><line x1="2" y1="10" x2="22" y2="10"/>
{% elif name == 'key' %}<path d="M21 2l-2 2m-7.61 7.61a5.5 5.5 0 1 1-7.78 7.78 5.5 5.5 0 0 1 7.78-7.78zm0 0L15.5 7.5m0 0l3 3L22 7l-3-3m-3.5 3.5L19 4"/>
{% elif name == 'box' %}<path d="M21 16V8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73l7 4a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16z"/><polyline points="3.27 6.96 12 12.01 20.73 6.96"/><line x1="12" y1="22.08" x2="12" y2="12"/>
{% endif %}
</svg>
{%- endmacro %}"""

base = """{% from 'icons.html' import icon %}<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{% block title %}Campus Connect{% endblock %}</title>
    <link rel="stylesheet" href="{{ url_for('static', filename='css/style.css') }}">
</head>
<body>
    {% set ep = request.endpoint or '' %}
    {% if session.user_id %}
    <nav class="navbar">
        <a href="{{ url_for('auth.dashboard') }}" class="nav-brand">
            <div class="brand-mark">{{ icon('cap', 20) }}</div>
            <div>Campus <span>Connect</span></div>
        </a>
        <div class="nav-links">
            <a href="{{ url_for('auth.dashboard') }}" class="{{ 'active' if ep.startswith('auth.dashboard') }}">{{ icon('grid', 16) }} Dashboard</a>
            <a href="{{ url_for('lost_found.index') }}" class="{{ 'active' if ep.startswith('lost_found') }}">{{ icon('search', 16) }} Lost &amp; Found</a>
            <a href="{{ url_for('blood_centre.index') }}" class="{{ 'active' if ep.startswith('blood_centre') }}">{{ icon('blood', 16) }} Blood Centre</a>
            <a href="{{ url_for('campus_feed.index') }}" class="{{ 'active' if ep.startswith('campus_feed') }}">{{ icon('bell', 16) }} Campus Feed</a>
            <a href="{{ url_for('marketplace.index') }}" class="{{ 'active' if ep.startswith('marketplace') }}">{{ icon('bag', 16) }} Marketplace</a>
            {% if session.role == 'admin' %}
            <a href="{{ url_for('admin.index') }}" class="{{ 'active' if ep.startswith('admin') }}">{{ icon('shield', 16) }} Admin</a>
            {% endif %}
        </div>
        <div class="nav-user">
            <div class="avatar">{{ session.user_name[:1] | upper }}</div>
            <span>{{ session.user_name }}</span>
            {% if session.role == 'admin' %}<span class="admin-badge">Admin</span>{% endif %}
            <a href="{{ url_for('auth.logout') }}" class="logout-btn">{{ icon('logout', 15) }} Logout</a>
        </div>
    </nav>
    {% endif %}
    <div class="container">
        {% with messages = get_flashed_messages(with_categories=true) %}
            {% if messages %}
                {% for category, message in messages %}
                    <div class="alert alert-{{ category }}">{{ message }}</div>
                {% endfor %}
            {% endif %}
        {% endwith %}
        {% block content %}{% endblock %}
    </div>
    <div class="footer">Campus Connect &middot; MCA Mini Project &middot; NCERC</div>
    <script src="{{ url_for('static', filename='js/main.js') }}"></script>
</body>
</html>"""

login = """{% extends 'base.html' %}
{% from 'icons.html' import icon %}
{% block title %}Login - Campus Connect{% endblock %}
{% block content %}
<div class="auth-wrap">
    <div class="auth-hero">
        <div class="brand-mark">{{ icon('cap', 30) }}</div>
        <h1>Campus<br><span>Connect</span></h1>
        <p>One platform for everything happening on your campus.</p>
        <ul class="auth-points">
            <li>{{ icon('search', 18) }} Lost &amp; Found</li>
            <li>{{ icon('blood', 18) }} Blood Centre</li>
            <li>{{ icon('bell', 18) }} Campus Feed</li>
            <li>{{ icon('bag', 18) }} Marketplace</li>
        </ul>
    </div>
    <div class="auth-card">
        <h2>Welcome back</h2>
        <p class="auth-subtitle">Login with your Roll ID to continue</p>
        <form method="POST" action="{{ url_for('auth.login') }}">
            <div class="form-group">
                <label for="roll_id">Roll ID</label>
                <input type="text" id="roll_id" name="roll_id" placeholder="Enter your Roll ID" required>
            </div>
            <div class="form-group">
                <label for="password">Password</label>
                <input type="password" id="password" name="password" placeholder="Enter your password" required>
            </div>
            <button type="submit" class="btn btn-primary btn-full">Login {{ icon('arrow', 16) }}</button>
        </form>
        <p class="auth-switch">Don't have an account? <a href="{{ url_for('auth.register') }}">Register here</a></p>
    </div>
</div>
{% endblock %}"""

register = """{% extends 'base.html' %}
{% from 'icons.html' import icon %}
{% block title %}Register - Campus Connect{% endblock %}
{% block content %}
<div class="auth-wrap">
    <div class="auth-hero">
        <div class="brand-mark">{{ icon('cap', 30) }}</div>
        <h1>Join<br><span>Campus Connect</span></h1>
        <p>Create your account and get access to every campus service in one place.</p>
        <ul class="auth-points">
            <li>{{ icon('search', 18) }} Lost &amp; Found</li>
            <li>{{ icon('blood', 18) }} Blood Centre</li>
            <li>{{ icon('bell', 18) }} Campus Feed</li>
            <li>{{ icon('bag', 18) }} Marketplace</li>
        </ul>
    </div>
    <div class="auth-card">
        <h2>Create account</h2>
        <p class="auth-subtitle">Fill in your details to get started</p>
        <form method="POST" action="{{ url_for('auth.register') }}">
            <div class="form-group">
                <label for="name">Full Name</label>
                <input type="text" id="name" name="name" placeholder="Enter your full name" required>
            </div>
            <div class="form-row">
                <div class="form-group">
                    <label for="roll_id">Roll ID</label>
                    <input type="text" id="roll_id" name="roll_id" placeholder="e.g. MCA24001" required>
                </div>
                <div class="form-group">
                    <label for="email">Email</label>
                    <input type="email" id="email" name="email" placeholder="you@example.com" required>
                </div>
            </div>
            <div class="form-group">
                <label for="password">Password</label>
                <input type="password" id="password" name="password" placeholder="Create a password" required>
            </div>
            <div class="form-group">
                <label for="secret_key">Admin Secret Key (optional)</label>
                <input type="password" id="secret_key" name="secret_key" placeholder="Leave blank if you are a student">
                <div class="hint">Only college management needs this key.</div>
            </div>
            <button type="submit" class="btn btn-primary btn-full">Register {{ icon('arrow', 16) }}</button>
        </form>
        <p class="auth-switch">Already have an account? <a href="{{ url_for('auth.login') }}">Login here</a></p>
    </div>
</div>
{% endblock %}"""

dashboard = """{% extends 'base.html' %}
{% from 'icons.html' import icon %}
{% block title %}Dashboard - Campus Connect{% endblock %}
{% block content %}
{% set c = counts or {} %}

<!-- HERO LANDING SECTION -->
<div style="
    min-height: calc(100vh - 90px);
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    text-align: center;
    padding: 2rem 1rem;
    position: relative;
    overflow: hidden;
">
    <!-- Background glow blobs -->
    <div style="position:absolute;top:-80px;left:50%;transform:translateX(-50%);width:700px;height:400px;border-radius:50%;background:radial-gradient(ellipse,rgba(34,211,238,0.14),transparent 70%);pointer-events:none;"></div>
    <div style="position:absolute;bottom:40px;left:10%;width:400px;height:300px;border-radius:50%;background:radial-gradient(ellipse,rgba(167,139,250,0.1),transparent 70%);pointer-events:none;"></div>

    <!-- Chip -->
    <span class="hero-chip" style="margin-bottom:1.5rem;">
        {{ icon('shield', 14) }}
        {{ 'Administrator Access' if session.role == 'admin' else 'Student Portal' }}
    </span>

    <!-- Big title -->
    <div style="font-family:'Space Grotesk',sans-serif;font-size:clamp(3rem,10vw,7rem);font-weight:700;line-height:1;letter-spacing:-2px;margin-bottom:1.2rem;">
        <span style="color:var(--text);">CAMPUS</span><br>
        <span style="
            color:transparent;
            -webkit-text-stroke:2px var(--accent);
            text-stroke:2px var(--accent);
        ">CONNECT</span>
    </div>

    <!-- Tagline -->
    <p style="font-size:1.1rem;color:var(--text-dim);max-width:480px;margin-bottom:0.5rem;">
        Welcome back, <strong style="color:var(--text);">{{ session.user_name }}</strong>
    </p>
    <p style="font-size:0.95rem;color:var(--text-muted);max-width:440px;margin-bottom:2.2rem;">
        Everything happening on your campus, in one place.
    </p>

    <!-- Quick actions -->
    <div style="display:flex;flex-wrap:wrap;gap:0.75rem;justify-content:center;margin-bottom:3rem;">
        <a class="btn btn-primary" href="{{ url_for('lost_found.index') }}">{{ icon('plus', 16) }} Report an item</a>
        <a class="btn btn-ghost" href="{{ url_for('blood_centre.index') }}">{{ icon('blood', 16) }} Request blood</a>
        <a class="btn btn-ghost" href="{{ url_for('marketplace.index') }}">{{ icon('tag', 16) }} Sell something</a>
    </div>

    <!-- Scroll hint -->
    <div style="display:flex;flex-direction:column;align-items:center;gap:0.4rem;color:var(--text-muted);font-size:0.78rem;animation:bounce 2s infinite;">
        <span>Scroll to explore modules</span>
        <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polyline points="6 9 12 15 18 9"/></svg>
    </div>
</div>

<style>
@keyframes bounce {
    0%,100%{transform:translateY(0);}
    50%{transform:translateY(6px);}
}
</style>

<!-- MODULES SECTION -->
<div style="padding-top:1rem;">
    <div class="section-title">Your Modules <span class="count-pill">{{ '5' if session.role == 'admin' else '4' }}</span></div>

    <div class="module-grid">
        <a href="{{ url_for('lost_found.index') }}" class="module-card mod-lost">
            <div class="module-top">
                <div class="module-icon">{{ icon('search', 26) }}</div>
                <span class="module-count">{{ c.lost_found or 0 }} open</span>
            </div>
            <h3>Lost &amp; Found</h3>
            <p>Report lost items or find what others have found on campus.</p>
            <span class="module-link">Open module {{ icon('arrow', 16) }}</span>
        </a>
        <a href="{{ url_for('blood_centre.index') }}" class="module-card mod-blood">
            <div class="module-top">
                <div class="module-icon">{{ icon('blood', 26) }}</div>
                <span class="module-count">{{ c.blood or 0 }} active</span>
            </div>
            <h3>Blood Centre</h3>
            <p>Request blood donations or respond to urgent needs.</p>
            <span class="module-link">Open module {{ icon('arrow', 16) }}</span>
        </a>
        <a href="{{ url_for('campus_feed.index') }}" class="module-card mod-feed">
            <div class="module-top">
                <div class="module-icon">{{ icon('bell', 26) }}</div>
                <span class="module-count">{{ c.feed or 0 }} posts</span>
            </div>
            <h3>Campus Feed</h3>
            <p>Announcements and cultural events from college management.</p>
            <span class="module-link">Open module {{ icon('arrow', 16) }}</span>
        </a>
        <a href="{{ url_for('marketplace.index') }}" class="module-card mod-market">
            <div class="module-top">
                <div class="module-icon">{{ icon('bag', 26) }}</div>
                <span class="module-count">{{ c.market or 0 }} for sale</span>
            </div>
            <h3>Marketplace</h3>
            <p>Buy, sell or exchange books, notes and gadgets.</p>
            <span class="module-link">Open module {{ icon('arrow', 16) }}</span>
        </a>
    </div>

    {% if session.role == 'admin' %}
    <div class="admin-banner mod-admin" style="margin-top:1.25rem;">
        <div class="ab-left">
            <div class="module-icon" style="color:#fbbf24;background:rgba(251,191,36,.14);border-color:rgba(251,191,36,.35);">{{ icon('shield', 26) }}</div>
            <div>
                <h3>Admin Panel</h3>
                <p>Manage users and view platform-wide statistics.</p>
            </div>
        </div>
        <a class="btn btn-primary" href="{{ url_for('admin.index') }}">Open panel {{ icon('arrow', 16) }}</a>
    </div>
    {% endif %}
</div>
{% endblock %}"""

blood_centre = """{% extends 'base.html' %}
{% from 'icons.html' import icon %}
{% block title %}Blood Centre - Campus Connect{% endblock %}
{% block content %}
<div class="mod-blood">
    <div class="page-header">
        <div class="ph-left">
            <div class="ph-icon">{{ icon('blood', 28) }}</div>
            <div>
                <h1>Blood Centre</h1>
                <p>Post a blood request or respond to someone in need.</p>
            </div>
        </div>
    </div>

    <div class="form-card">
        <h2>{{ icon('plus', 20) }} Post a Blood Request</h2>
        <form method="POST" action="{{ url_for('blood_centre.post') }}">
            <div class="form-row">
                <div class="form-group">
                    <label for="blood_group">Blood Group</label>
                    <select id="blood_group" name="blood_group" required>
                        <option value="" disabled selected>Select blood group</option>
                        <option value="A+">A+</option>
                        <option value="A-">A-</option>
                        <option value="B+">B+</option>
                        <option value="B-">B-</option>
                        <option value="AB+">AB+</option>
                        <option value="AB-">AB-</option>
                        <option value="O+">O+</option>
                        <option value="O-">O-</option>
                    </select>
                </div>
                <div class="form-group">
                    <label for="units">Units Required</label>
                    <input type="number" id="units" name="units" min="1" max="10" placeholder="e.g. 2" required>
                </div>
            </div>
            <div class="form-row">
                <div class="form-group">
                    <label for="hospital">Hospital / Location</label>
                    <input type="text" id="hospital" name="hospital" placeholder="e.g. NCERC Medical Centre" required>
                </div>
                <div class="form-group">
                    <label for="urgency">Urgency Level</label>
                    <select id="urgency" name="urgency" required>
                        <option value="" disabled selected>Select urgency</option>
                        <option value="urgent">Urgent</option>
                        <option value="normal">Normal</option>
                    </select>
                </div>
            </div>
            <button type="submit" class="btn btn-primary">{{ icon('blood', 16) }} Post Request</button>
        </form>
    </div>

    <div class="section-title">Blood Requests <span class="count-pill">{{ requests|length }}</span></div>
    {% if requests %}
    <div class="listing-grid">
        {% for req in requests %}
        <div class="card">
            <div class="card-header">
                <div class="blood-head">
                    <div class="bg-pill">{{ req.blood_group }}</div>
                    <div>
                        <div class="card-title">{{ req.units }} unit(s) needed</div>
                        <div class="meta-row"><span>{{ icon('pin', 14) }} {{ req.hospital }}</span></div>
                    </div>
                </div>
                <div class="badge-stack">
                    <span class="badge badge-{{ req.urgency }}">{{ req.urgency }}</span>
                    <span class="badge badge-{{ req.status }}">{{ req.status }}</span>
                </div>
            </div>
            <div class="card-body">
                <div class="poster" style="margin-bottom:0.7rem;">
                    <div class="avatar">{{ req.requester_name[:1] | upper }}</div>
                    <div><strong>{{ req.requester_name }}</strong><small>{{ req.requester_email }}</small></div>
                </div>
                <span class="donor-count">{{ icon('heart', 15) }} {{ req.donor_count }} donor(s) responded</span>
            </div>
            {% if req.requester_id == session.user_id and my_request_donors.get(req.id) %}
            <div class="donor-list">
                <div class="donor-title">Donors who responded</div>
                {% for donor in my_request_donors[req.id] %}
                <div class="donor-item"><span>{{ donor.name }}</span> &middot; {{ donor.email }} &middot; {{ donor.roll_id }}</div>
                {% endfor %}
            </div>
            {% endif %}
            <div class="card-footer">
                <div class="meta-row" style="margin:0;"><span>{{ icon('clock', 14) }} {{ req.created_at[:16] }}</span></div>
                <div class="card-actions">
                    {% if req.status == 'open' %}
                        {% if req.requester_id != session.user_id %}
                            {% if req.id in already_donated_ids %}
                            <span class="btn btn-sm btn-outline" style="opacity:0.55;cursor:default;">{{ icon('check', 14) }} Responded</span>
                            {% else %}
                            <form method="POST" action="{{ url_for('blood_centre.donate', request_id=req.id) }}">
                                <button type="submit" class="btn btn-primary btn-sm">{{ icon('heart', 14) }} I can donate</button>
                            </form>
                            {% endif %}
                        {% endif %}
                        {% if req.requester_id == session.user_id or session.role == 'admin' %}
                        <form method="POST" action="{{ url_for('blood_centre.close', request_id=req.id) }}">
                            <button type="submit" class="btn btn-outline btn-sm">Close</button>
                        </form>
                        {% endif %}
                    {% endif %}
                    {% if req.requester_id == session.user_id or session.role == 'admin' %}
                    <form method="POST" action="{{ url_for('blood_centre.delete', request_id=req.id) }}" onsubmit="return confirm('Delete this request?')">
                        <button type="submit" class="btn btn-danger btn-sm">{{ icon('trash', 14) }}</button>
                    </form>
                    {% endif %}
                </div>
            </div>
        </div>
        {% endfor %}
    </div>
    {% else %}
    <div class="empty-state">
        <div class="empty-icon">{{ icon('blood', 32) }}</div>
        <h3>No blood requests yet</h3>
        <p>Post a request if you or someone needs blood urgently.</p>
    </div>
    {% endif %}
</div>
{% endblock %}"""

campus_feed = """{% extends 'base.html' %}
{% from 'icons.html' import icon %}
{% block title %}Campus Feed - Campus Connect{% endblock %}
{% block content %}
<div class="mod-feed">
    <div class="page-header">
        <div class="ph-left">
            <div class="ph-icon">{{ icon('bell', 28) }}</div>
            <div>
                <h1>Campus Feed</h1>
                <p>Announcements and cultural events from college management.</p>
            </div>
        </div>
    </div>

    {% if session.role == 'admin' %}
    <div class="form-card">
        <h2>{{ icon('plus', 20) }} Post to Campus Feed</h2>
        <form method="POST" action="{{ url_for('campus_feed.post') }}" enctype="multipart/form-data">
            <div class="form-group">
                <label>Post Type</label>
                <div class="role-toggle">
                    <input type="radio" id="announcement" name="type" value="announcement" checked>
                    <label for="announcement">Announcement</label>
                    <input type="radio" id="culture" name="type" value="culture">
                    <label for="culture">Culture Event</label>
                </div>
            </div>
            <div class="form-group">
                <label for="title">Title</label>
                <input type="text" id="title" name="title" placeholder="Post title" required>
            </div>
            <div class="form-group">
                <label for="body">Description</label>
                <textarea id="body" name="body" placeholder="Write the details here..." required></textarea>
            </div>
            <div class="form-row">
                <div class="form-group">
                    <label for="event_date">Event Date (optional)</label>
                    <input type="date" id="event_date" name="event_date">
                </div>
                <div class="form-group">
                    <label>Image (optional)</label>
                    <div class="file-input-wrapper">
                        <input type="file" name="image" accept="image/*">
                        <div class="file-input-label">Choose an image</div>
                    </div>
                </div>
            </div>
            <button type="submit" class="btn btn-primary">{{ icon('check', 16) }} Publish</button>
        </form>
    </div>
    {% endif %}

    <div class="section-title">Latest Posts <span class="count-pill">{{ posts|length }}</span></div>
    {% if posts %}
    <div class="listing-grid">
        {% for post in posts %}
        <div class="card">
            {% if post.image_path %}
            <img src="{{ url_for('static', filename='uploads/' + post.image_path) }}" alt="{{ post.title }}" class="item-image">
            {% endif %}
            <div class="card-header">
                <div>
                    <div class="card-title">{{ post.title }}</div>
                    <div class="meta-row">
                        <span>{{ icon('user', 14) }} {{ post.admin_name }}</span>
                        <span>{{ icon('clock', 14) }} {{ post.created_at[:16] }}</span>
                        {% if post.event_date %}<span>{{ icon('calendar', 14) }} {{ post.event_date }}</span>{% endif %}
                    </div>
                </div>
                <span class="badge badge-{{ post.type }}">{{ 'Announcement' if post.type == 'announcement' else 'Culture Event' }}</span>
            </div>
            <div class="card-body">{{ post.body }}</div>
            {% if session.role == 'admin' %}
            <div class="card-footer" style="justify-content:flex-end;">
                <form method="POST" action="{{ url_for('campus_feed.delete', post_id=post.id) }}" onsubmit="return confirm('Delete this post?')">
                    <button type="submit" class="btn btn-danger btn-sm">{{ icon('trash', 14) }} Delete</button>
                </form>
            </div>
            {% endif %}
        </div>
        {% endfor %}
    </div>
    {% else %}
    <div class="empty-state">
        <div class="empty-icon">{{ icon('bell', 32) }}</div>
        <h3>No posts yet</h3>
        <p>Check back soon for campus announcements and events.</p>
    </div>
    {% endif %}
</div>
{% endblock %}"""

marketplace = """{% extends 'base.html' %}
{% from 'icons.html' import icon %}
{% block title %}Marketplace - Campus Connect{% endblock %}
{% block content %}
<div class="mod-market">
    <div class="page-header">
        <div class="ph-left">
            <div class="ph-icon">{{ icon('bag', 28) }}</div>
            <div>
                <h1>Marketplace</h1>
                <p>Buy, sell or exchange books, notes and gadgets with fellow students.</p>
            </div>
        </div>
    </div>

    <div class="form-card">
        <h2>{{ icon('plus', 20) }} List an Item</h2>
        <form method="POST" action="{{ url_for('marketplace.post') }}" enctype="multipart/form-data">
            <div class="form-row">
                <div class="form-group">
                    <label for="title">Item Title</label>
                    <input type="text" id="title" name="title" placeholder="e.g. Data Structures Textbook" required>
                </div>
                <div class="form-group">
                    <label for="price">Price (Rs.)</label>
                    <input type="number" id="price" name="price" min="0" step="0.01" placeholder="e.g. 150" required>
                </div>
            </div>
            <div class="form-row">
                <div class="form-group">
                    <label for="category">Category</label>
                    <select id="category" name="category" required>
                        <option value="" disabled selected>Select category</option>
                        <option value="book">Book</option>
                        <option value="notes">Notes</option>
                        <option value="gadget">Gadget</option>
                        <option value="other">Other</option>
                    </select>
                </div>
                <div class="form-group">
                    <label for="condition">Condition</label>
                    <select id="condition" name="condition" required>
                        <option value="" disabled selected>Select condition</option>
                        <option value="new">New</option>
                        <option value="good">Good</option>
                    </select>
                </div>
            </div>
            <div class="form-group">
                <label for="description">Description</label>
                <textarea id="description" name="description" placeholder="Describe the item..." required></textarea>
            </div>
            <div class="form-group">
                <label>Image (optional)</label>
                <div class="file-input-wrapper">
                    <input type="file" name="image" accept="image/*">
                    <div class="file-input-label">Choose an image</div>
                </div>
            </div>
            <button type="submit" class="btn btn-primary">{{ icon('tag', 16) }} List Item</button>
        </form>
    </div>

    <div class="section-title">All Listings <span class="count-pill">{{ items|length }}</span></div>
    {% if items %}
    <div class="listing-grid">
        {% for item in items %}
        <div class="card">
            {% if item.image_path %}
            <img src="{{ url_for('static', filename='uploads/' + item.image_path) }}" alt="{{ item.title }}" class="item-image">
            {% endif %}
            <div class="card-header">
                <div>
                    <div class="card-title">{{ item.title }}</div>
                    <div class="meta-row">
                        <span>{{ icon('box', 14) }} {{ item.category | capitalize }}</span>
                        <span class="badge badge-cond">{{ item.condition }}</span>
                    </div>
                </div>
                <div class="badge-stack">
                    <span class="price">Rs. {{ "%.2f" | format(item.price) }}</span>
                    <span class="badge badge-{{ item.status }}">{{ item.status }}</span>
                </div>
            </div>
            <div class="card-body">{{ item.description }}</div>
            <div class="card-footer">
                <div class="poster">
                    <div class="avatar">{{ item.seller_name[:1] | upper }}</div>
                    <div><strong>{{ item.seller_name }}</strong><small>{{ item.seller_email }}</small></div>
                </div>
                <div class="card-actions">
                    {% if item.seller_id == session.user_id or session.role == 'admin' %}
                        {% if item.status == 'available' %}
                        <form method="POST" action="{{ url_for('marketplace.mark_sold', item_id=item.id) }}">
                            <button type="submit" class="btn btn-outline btn-sm">{{ icon('check', 14) }} Mark sold</button>
                        </form>
                        {% endif %}
                        <form method="POST" action="{{ url_for('marketplace.delete', item_id=item.id) }}" onsubmit="return confirm('Delete this listing?')">
                            <button type="submit" class="btn btn-danger btn-sm">{{ icon('trash', 14) }}</button>
                        </form>
                    {% endif %}
                </div>
            </div>
        </div>
        {% endfor %}
    </div>
    {% else %}
    <div class="empty-state">
        <div class="empty-icon">{{ icon('bag', 32) }}</div>
        <h3>No listings yet</h3>
        <p>Be the first to list something on the marketplace.</p>
    </div>
    {% endif %}
</div>
{% endblock %}"""

admin_panel = """{% extends 'base.html' %}
{% from 'icons.html' import icon %}
{% block title %}Admin Panel - Campus Connect{% endblock %}
{% block content %}
<div class="mod-admin">
    <div class="page-header">
        <div class="ph-left">
            <div class="ph-icon">{{ icon('shield', 28) }}</div>
            <div>
                <h1>Admin Panel</h1>
                <p>Manage users and view platform-wide statistics.</p>
            </div>
        </div>
    </div>

    <div class="stat-grid">
        <div class="stat-card mod-admin">
            <div class="stat-icon">{{ icon('users', 22) }}</div>
            <div><div class="stat-num">{{ stats.total_users }}</div><div class="stat-label">Total Users</div></div>
        </div>
        <div class="stat-card mod-lost">
            <div class="stat-icon">{{ icon('search', 22) }}</div>
            <div><div class="stat-num">{{ stats.total_lost_found }}</div><div class="stat-label">Lost &amp; Found Posts</div></div>
        </div>
        <div class="stat-card mod-blood">
            <div class="stat-icon">{{ icon('blood', 22) }}</div>
            <div><div class="stat-num">{{ stats.total_blood_requests }}</div><div class="stat-label">Blood Requests</div></div>
        </div>
        <div class="stat-card mod-market">
            <div class="stat-icon">{{ icon('bag', 22) }}</div>
            <div><div class="stat-num">{{ stats.total_marketplace }}</div><div class="stat-label">Marketplace Listings</div></div>
        </div>
        <div class="stat-card mod-feed">
            <div class="stat-icon">{{ icon('bell', 22) }}</div>
            <div><div class="stat-num">{{ stats.total_feed }}</div><div class="stat-label">Campus Feed Posts</div></div>
        </div>
    </div>

    <div class="section-title">Registered Users <span class="count-pill">{{ users|length }}</span></div>
    {% if users %}
    <div class="table-wrap">
        <table class="table">
            <thead>
                <tr>
                    <th>Name</th>
                    <th>Roll ID</th>
                    <th>Email</th>
                    <th>Role</th>
                    <th>Joined</th>
                    <th>Action</th>
                </tr>
            </thead>
            <tbody>
                {% for user in users %}
                <tr>
                    <td><div class="user-cell"><div class="avatar">{{ user.name[:1] | upper }}</div>{{ user.name }}</div></td>
                    <td>{{ user.roll_id }}</td>
                    <td>{{ user.email }}</td>
                    <td><span class="badge badge-{{ user.role }}">{{ user.role }}</span></td>
                    <td>{{ user.created_at[:10] }}</td>
                    <td>
                        {% if user.id != session.user_id %}
                        <form method="POST" action="{{ url_for('admin.delete_user', user_id=user.id) }}" onsubmit="return confirm('Delete this user?')">
                            <button type="submit" class="btn btn-danger btn-sm">{{ icon('trash', 14) }} Delete</button>
                        </form>
                        {% else %}
                        <span style="font-size:0.78rem;color:var(--text-muted);">You</span>
                        {% endif %}
                    </td>
                </tr>
                {% endfor %}
            </tbody>
        </table>
    </div>
    {% else %}
    <div class="empty-state">
        <div class="empty-icon">{{ icon('users', 32) }}</div>
        <h3>No users yet</h3>
        <p>Users will appear here once they register.</p>
    </div>
    {% endif %}
</div>
{% endblock %}"""

files = {
    'templates/icons.html': icons,
    'templates/base.html': base,
    'templates/auth/login.html': login,
    'templates/auth/register.html': register,
    'templates/auth/dashboard.html': dashboard,
    'templates/lost_found/index.html': lost_found,
    'templates/blood_centre/index.html': blood_centre,
    'templates/campus_feed/index.html': campus_feed,
    'templates/marketplace/index.html': marketplace,
    'templates/admin/index.html': admin_panel,
}

for path, content in files.items():
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f'Written: {path}')

print('All done!')