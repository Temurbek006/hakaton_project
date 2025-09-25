# {% extends 'homebase.html' %}
# {% load static %}
# {% block title %}Groups - Bloom{% endblock %}
# {% block content %}

# <style>
# /* ====== SCOPE EVERYTHING TO THIS PAGE ====== */
# .bloom-groups { --primary:#4f46e5; --primary-2:#4338ca; --ink:#0f172a; --muted:#64748b;
#   --border:#e5e7eb; --bg:#f7f8fb; --white:#fff; --success:#10b981; --warn:#f59e0b; --danger:#ef4444;
#   --shadow:0 14px 40px rgba(2,6,23,.08), 0 6px 18px rgba(2,6,23,.06);
#   font-family: Inter,system-ui,Segoe UI,Roboto,Helvetica,Arial,sans-serif;
# }
# .bloom-groups .container {max-width:1180px;margin:0 auto;padding:24px 16px;}
# .bloom-groups .titlebar{display:flex;align-items:center;justify-content:space-between;margin-bottom:16px}
# .bloom-groups .h1{font-size:22px;font-weight:800;color:var(--ink);letter-spacing:.2px}
# .bloom-groups .btn{display:inline-flex;align-items:center;gap:8px;padding:10px 14px;border-radius:12px;
#   font-weight:700;border:1px solid transparent;cursor:pointer;transition:.2s;user-select:none}
# .bloom-groups .btn-primary{background:var(--primary);color:#fff;box-shadow:0 8px 22px rgba(79,70,229,.22)}
# .bloom-groups .btn-primary:hover{background:var(--primary-2)}
# .bloom-groups .btn-ghost{background:#fff;border-color:var(--border);color:var(--ink)}
# .bloom-groups .btn-ghost:hover{background:#f8fafc}

# .bloom-groups .grid{display:grid;grid-template-columns:320px 1fr;gap:18px}
# @media (max-width: 980px){.bloom-groups .grid{grid-template-columns:1fr}}

#   /* Sidebar */
# .bg-card{background:#fff;border-radius:16px;box-shadow:var(--shadow)}
# .sidebar .search{padding:12px;border-bottom:1px solid var(--border)}
# .sidebar .search .input{width:100%;border:1px solid var(--border);border-radius:12px;padding:10px 14px 10px 38px;
#   font-weight:600;color:var(--ink);outline:none}
# .sidebar .search .icon{position:absolute;left:20px;top:17px;color:#94a3b8}
# .sidebar .list{max-height:60vh;overflow:auto}
# .sidebar .row{display:flex;align-items:center;justify-content:space-between;gap:8px;
#   padding:12px 16px;border-top:1px solid var(--border);cursor:pointer;transition:.15s}
# .sidebar .row:first-child{border-top:0}
# .sidebar .row:hover{background:#f8fafc}
# .sidebar .row.active{background:#eef2ff;border-left:3px solid var(--primary)}
# .sidebar .name{font-weight:700;color:#0f172a;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
# .chip{font-size:11px;font-weight:800;letter-spacing:.3px;border-radius:999px;padding:4px 8px}
# .chip-open{background:#e8f7f1;color:#065f46;border:1px solid #b7f0db}
# .chip-closed{background:#fee2e2;color:#991b1b;border:1px solid #fecaca}

#   /* Chat card */
# .chat{background:#fff;border-radius:16px;box-shadow:var(--shadow);display:flex;flex-direction:column;min-height:480px}
# .chat .head{display:flex;align-items:center;justify-content:space-between;padding:14px 16px;border-bottom:1px solid var(--border)}
# .chat .title{font-size:18px;font-weight:800;color:var(--ink)}
# .chat .desc{font-size:13px;color:#748094;margin-top:2px}
# .chat .scroller{flex:1;background:var(--bg);padding:16px;overflow:auto}
# .empty{min-height:280px;display:grid;place-items:center;color:#8a93a5;text-align:center}
# .empty .bubble{width:54px;height:54px;background:#e8ecf5;border-radius:16px;display:grid;place-items:center;margin:0 auto 8px}

#   /* Day separator */
# .day{position:sticky;top:6px;z-index:1;display:flex;align-items:center;gap:8px;margin:12px 0}
# .day::before,.day::after{content:"";height:1px;background:#e3e6ee;flex:1}
# .day .d{background:#fff;border:1px solid #e3e6ee;border-radius:999px;padding:2px 10px;color:#64748b;font-weight:700;font-size:11px}

#   /* Message rows */
# .msg{display:flex;align-items:flex-end;gap:10px;margin:10px 0}
# .msg.mine{justify-content:flex-end}
# .avatar{width:36px;height:36px;border-radius:50%;display:grid;place-items:center;
#   background:#eef2ff;color:#4338ca;font-weight:900}
# .bubble{max-width:68%;background:#fff;border:1px solid #eaeef7;border-radius:16px 16px 16px 6px;padding:10px 12px;
#   box-shadow:0 8px 18px rgba(2,6,23,.04)}
# .meta{display:flex;align-items:center;gap:8px;margin-bottom:4px}
# .name{font-weight:800;color:#0f172a;font-size:13px}
# .time{font-size:11px;color:#94a3b8;font-weight:800}
# .msg.mine .bubble{background:var(--primary);border-color:transparent;color:#fff;border-radius:16px 16px 6px 16px}
# .msg.mine .meta .name{color:#c7d2fe}
# .msg.mine .time{color:#e0e7ff}
# .msg.mine .avatar{order:2;background:#dbeafe;color:#1e3a8a}

#   /* Composer */
# .compose{border-top:1px solid var(--border);padding:12px;background:#fff;border-radius:0 0 16px 16px}
# .compose .row{display:flex;align-items:end;gap:10px}
# .compose textarea{flex:1;border:1px solid var(--border);border-radius:14px;padding:12px 14px;min-height:46px;max-height:160px;resize:vertical;font-weight:600}
# .compose textarea:focus{outline:none;border-color:var(--primary);box-shadow:0 0 0 3px rgb(79 70 229 / .12)}
# .compose .send{min-width:92px}

#   /* Admin bar */
# .adminbar{display:flex;gap:8px;justify-content:flex-end;padding:10px 12px;border-top:1px solid var(--border);background:#f8fafc;border-radius:0 0 16px 16px}
# .btn-warn{background:var(--warn);color:#fff}
# .btn-warn:hover{filter:brightness(.95)}
# .btn-danger{background:var(--danger);color:#fff}
# .btn-danger:hover{filter:brightness(.95)}

#   /* Modal (overlay + panel) */
# .modal{position:fixed;inset:0;display:none;align-items:center;justify-content:center;background:rgba(15,23,42,.55);backdrop-filter:blur(4px);z-index:60}
# .modal.open{display:flex;animation:fade .18s ease-out}
# @keyframes fade{from{opacity:0}to{opacity:1}}
# .panel{width:min(560px,92vw);background:#fff;border-radius:18px;box-shadow:var(--shadow);transform:translateY(6px) scale(.98);opacity:0;animation:pop .22s .02s ease-out forwards}
# @keyframes pop{to{transform:none;opacity:1}}
# .p-head{display:flex;align-items:center;justify-content:space-between;padding:18px 20px;border-bottom:1px solid var(--border)}
# .p-title{font-weight:800;font-size:18px}
# .p-close{width:40px;height:40px;border:0;background:transparent;border-radius:10px;color:#64748b;cursor:pointer}
# .p-close:hover{background:#f1f5f9;color:#0f172a}
# .p-body{padding:18px 20px;display:grid;gap:12px}
# .row{display:grid;gap:6px}
# .label{font-weight:800;font-size:13px;color:#334155}
# .input,.textarea{width:100%;border:1px solid var(--border);border-radius:12px;padding:10px 12px;font-weight:600}
# .textarea{min-height:92px;resize:vertical}
# .input:focus,.textarea:focus{outline:none;border-color:var(--primary);box-shadow:0 0 0 3px rgb(79 70 229 / .12)}
# .p-foot{padding:14px 20px;border-top:1px solid var(--border);display:flex;justify-content:flex-end;gap:8px}
# .small{font-size:12px;color:#94a3b8;font-weight:800}
# </style>

# <section class="bloom-groups">
#   <div class="container">
#     <div class="titlebar">
#       <h1 class="h1">Groups</h1>
#       {% if request.user.is_authenticated and request.user.is_staff %}
#       <button class="btn btn-primary" onclick="openModal('groupModal')">＋ New Group</button>
#       {% endif %}
#     </div>

#     <div class="grid">
#       <!-- SIDEBAR -->
#       <aside class="sidebar bg-card">
#         <div class="search" style="position:relative">
#           <svg class="icon" width="16" height="16" viewBox="0 0 24 24" fill="none"><path stroke="#94a3b8" stroke-width="2" stroke-linecap="round" d="m21 21-4.35-4.35M11 18a7 7 0 1 1 0-14 7 7 0 0 1 0 14z"/></svg>
#           <input id="groupSearch" class="input" placeholder="Search groups…">
#         </div>
#         <div id="groupList" class="list">
#           {% for g in groups %}
#             <div class="row {% if current_group and g.id == current_group.id %}active{% endif %}" onclick="location.href='?group={{ g.id }}'">
#               <div class="name" title="{{ g.name }}">{{ g.name }}</div>
#               {% if g.is_closed %}
#                 <span class="chip chip-closed">CLOSED</span>
#               {% else %}
#                 <span class="chip chip-open">OPEN</span>
#               {% endif %}
#             </div>
#           {% empty %}
#             <div class="row"><div class="name" style="opacity:.6">No groups yet</div></div>
#           {% endfor %}
#         </div>
#       </aside>

#       <!-- CHAT -->
#       <main class="chat">
#         {% if current_group %}
#         <div class="head">
#           <div>
#             <div class="title">{{ current_group.name }}</div>
#             {% if current_group.description %}<div class="desc">{{ current_group.description }}</div>{% endif %}
#           </div>
#           {% if current_group.is_closed %}
#             <span class="chip chip-closed">CLOSED</span>
#           {% else %}
#             <span class="chip chip-open">OPEN</span>
#           {% endif %}
#         </div>

#         <div id="chatBox" class="scroller">
#           <div class="empty">
#             <div>
#               <div class="bubble">💬</div>
#               <div>Loading messages…</div>
#             </div>
#           </div>
#         </div>

#         <!-- Composer -->
#         <div class="compose">
#           {% if request.user.is_authenticated %}
#             {% if not current_group.is_closed %}
#             <div class="row">
#               <textarea id="chatInput" placeholder="Type your message…" maxlength="4000"></textarea>
#               <button class="btn btn-primary send" onclick="sendMessage()">Send</button>
#             </div>
#             {% else %}
#               <div style="text-align:center;color:#a1a8b6;font-weight:800">Messaging is disabled for closed groups.</div>
#             {% endif %}
#           {% else %}
#             <div style="text-align:center;color:#748094">You must <a href="{% url 'login' %}" style="color:var(--primary);font-weight:800">login</a> to send messages.</div>
#           {% endif %}
#         </div>

#         {% if is_owner_or_admin %}
#         <div class="adminbar">
#           {% if not current_group.is_closed %}
#             <button class="btn btn-warn" onclick="groupAction('close')">Close Group</button>
#           {% else %}
#             <button class="btn" style="background:var(--success);color:#fff" onclick="groupAction('reopen')">Reopen Group</button>
#           {% endif %}
#           <button class="btn btn-danger" onclick="groupAction('remove')">Delete Group</button>
#         </div>
#         {% endif %}

#         {% else %}
#         <div class="scroller">
#           <div class="empty">
#             <div>
#               <div class="bubble">💬</div>
#               <div class="title" style="font-weight:800;color:#6b7280">Please select a group from the left</div>
#             </div>
#           </div>
#         </div>
#         {% endif %}
#       </main>
#     </div>
#   </div>
# </section>

# {% if request.user.is_authenticated and request.user.is_staff %}
# <!-- CREATE GROUP MODAL -->
# <div id="groupModal" class="modal" role="dialog" aria-modal="true" aria-labelledby="modal-title">
#   <div class="panel" role="document" onclick="event.stopPropagation()">
#     <div class="p-head">
#       <div id="modal-title" class="p-title">Create New Group</div>
#       <button class="p-close" aria-label="Close" onclick="closeModal('groupModal')">✕</button>
#     </div>
#     <form id="createGroupForm" class="p-body">
#       <div class="row">
#         <label class="label" for="g-name">Group name</label>
#         <input id="g-name" name="name" class="input" placeholder="e.g., Clean Water Systems" required>
#       </div>
#       <div class="row">
#         <label class="label" for="g-desc">Description <span class="small">(optional)</span></label>
#         <textarea id="g-desc" name="description" class="textarea" placeholder="Short description…"></textarea>
#       </div>
#       <div class="row">
#         <label class="label" for="g-sdg">Related SDG <span class="small">(optional)</span></label>
#         <input id="g-sdg" name="sdg" class="input" placeholder="Clean Water &amp; Sanitation">
#       </div>
#       <label class="label" style="display:flex;align-items:center;gap:10px">
#         <input type="checkbox" name="is_closed" style="width:18px;height:18px;accent-color:var(--primary)"> Start as closed
#       </label>
#       <div class="p-foot">
#         <button type="button" class="btn btn-ghost" onclick="closeModal('groupModal')">Cancel</button>
#         <button id="createGroupBtn" type="submit" class="btn btn-primary">Create</button>
#       </div>
#     </form>
#   </div>
# </div>
# {% endif %}

# <script>
# /* ---------- helpers ---------- */
# function getCookie(name){let v=null;if(document.cookie){document.cookie.split(';').forEach(c=>{c=c.trim();if(c.startsWith(name+'='))v=decodeURIComponent(c.slice(name.length+1));});}return v;}
# function openModal(id){const m=document.getElementById(id);if(!m)return;m.classList.add('open');document.body.style.overflow='hidden';m.onclick=e=>{if(e.target===m)closeModal(id)};setTimeout(()=>m.querySelector('input,textarea')?.focus(),10);}
# function closeModal(id){const m=document.getElementById(id);if(!m)return;m.classList.remove('open');document.body.style.overflow='';}
# document.addEventListener('keydown',e=>{if(e.key==='Escape'&&document.getElementById('groupModal')?.classList.contains('open'))closeModal('groupModal')});

# /* ---------- search (client) ---------- */
# const s=document.getElementById('groupSearch'), list=document.getElementById('groupList');
# s?.addEventListener('input',()=>{const q=s.value.toLowerCase();list?.querySelectorAll('.row').forEach(li=>{li.style.display=li.textContent.toLowerCase().includes(q)?'flex':'none';});});

# {% if request.user.is_authenticated and request.user.is_staff %}
# // create group
# document.getElementById('createGroupForm')?.addEventListener('submit',async(e)=>{
#   e.preventDefault();const btn=document.getElementById('createGroupBtn');btn.disabled=true;btn.textContent='Creating…';
#   const f=new FormData(e.currentTarget);const payload=Object.fromEntries(f.entries());payload.is_closed=!!f.get('is_closed');
#   const res=await fetch('/api/groups/',{method:'POST',headers:{'Content-Type':'application/json','X-CSRFToken':getCookie('csrftoken')},body:JSON.stringify(payload)});
#   btn.disabled=false;btn.textContent='Create';
#   if(res.ok){closeModal('groupModal');location.href='/groups/';}
#   else{const err=await res.json().catch(()=>({detail:'Unknown error'}));alert(err.detail||JSON.stringify(err));}
# });
# {% endif %}

# {% if current_group %}
# const groupId={{ current_group.id }};
# const me=parseInt("{{ request.user.id|default:'0' }}");
# const box=document.getElementById('chatBox'); const input=document.getElementById('chatInput');

# function dayKey(d){const dt=new Date(d);return dt.getFullYear()+'-'+(dt.getMonth()+1)+'-'+dt.getDate();}
# function fmtTime(d){const dt=new Date(d);return dt.toLocaleTimeString([], {hour:'2-digit',minute:'2-digit'});}
# function fmtDay(d){const dt=new Date(d);const today=new Date();today.setHours(0,0,0,0);
#   const dd=new Date(dt);dd.setHours(0,0,0,0);
#   const diff=(today-dd)/86400000;
#   if(diff===0) return 'TODAY';
#   if(diff===-1) return 'TOMORROW';
#   if(diff===1) return 'YESTERDAY';
#   return dt.toLocaleDateString(undefined,{day:'2-digit',month:'short',year:'numeric'});}

# function avatar(initial){return `<div class="avatar">${initial}</div>`;}
# function bubble(m, mine){
#   const name = m.user_username || 'User';
#   const init = name.slice(0,1).toUpperCase();
#   return `
#   <div class="msg ${mine?'mine':''}">
#     ${mine?'':avatar(init)}
#     <div class="bubble">
#       <div class="meta"><span class="name">${mine?'You':name}</span><span class="time">${fmtTime(m.created_at)}</span></div>
#       <div class="text">${escapeHtml(m.text)}</div>
#     </div>
#     ${mine?avatar(( "{{ request.user.username|default_if_none:'' }}" ).slice(0,1).toUpperCase() || 'Y'):''}
#   </div>`;
# }
# function separator(label){return `<div class="day"><span class="d">${label}</span></div>`;}
# function escapeHtml(s){return (s||'').replace(/[&<>"']/g, m => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[m]));}

# async function loadMessages(){
#   try{
#     const r=await fetch(`/api/groups/${groupId}/messages/`);
#     if(!r.ok){box.innerHTML=`<div class="empty"><div>Failed to load (${r.status})</div></div>`;return;}
#     const msgs=await r.json();
#     if(!msgs.length){box.innerHTML=`<div class="empty"><div><div class="bubble">📝</div>No messages yet. Be the first!</div></div>`;return;}
#     // ensure ascending
#     msgs.sort((a,b)=> new Date(a.created_at)-new Date(b.created_at));
#     let html='', lastDay='';
#     msgs.forEach(m=>{
#       const dk=dayKey(m.created_at);
#       if(dk!==lastDay){ html += separator(fmtDay(m.created_at)); lastDay=dk; }
#       html += bubble(m, m.user===me);
#     });
#     box.innerHTML=html; box.scrollTop=box.scrollHeight;
#   }catch(e){box.innerHTML=`<div class="empty"><div>Error: ${e.message}</div></div>`;}
# }

# async function sendMessage(){
#   const text=input.value.trim(); if(!text) return;
#   const r=await fetch(`/api/groups/${groupId}/send/`,{
#     method:'POST',headers:{'Content-Type':'application/json','X-CSRFToken':getCookie('csrftoken')},body:JSON.stringify({text})
#   });
#   if(r.ok){ input.value=''; loadMessages(); }
# }
# input?.addEventListener('keydown',e=>{ if(e.key==='Enter' && !e.shiftKey){e.preventDefault();sendMessage();} });

# async function groupAction(action){
#   if(action==='remove' && !confirm('Delete this group?')) return;
#   const method = action==='remove' ? 'DELETE' : 'POST';
#   const r = await fetch(`/api/groups/${groupId}/${action}/`,{method,headers:{'X-CSRFToken':getCookie('csrftoken')}});
#   if(r.ok){ action==='remove' ? location.href='/groups/' : location.reload(); }
# }

# window.sendMessage=sendMessage; window.groupAction=groupAction;
# loadMessages(); setInterval(loadMessages, 3000);
# {% endif %}
# </script>

# {% endblock %}
