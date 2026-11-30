let sid = 'default';
const $ = id => document.getElementById(id);

function add(t) {
  let p = document.createElement('p');
  p.className = 'message';
  p.textContent = t;
  $('conversation').appendChild(p);
  $('conversation').scrollTop = 99999;
}

function render(d) {
  let s = d.state;
  $('room').textContent = s.room;
  $('inventory').textContent = s.inventory.join(', ') || 'empty';
  $('health').textContent = s.health;
  $('coins').textContent = s.coins;
  $('status').textContent = s.status;
  $('debug').textContent = JSON.stringify(d, null, 2);
  if (d.narration) add(d.narration);
}

async function call(url, body) {
  $('loading').hidden = false;
  try {
    let r = await fetch(url, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(body)
    });
    if (!r.ok) throw Error();
    render(await r.json());
  } catch (e) {
    add('Sorry, something went wrong.');
  } finally {
    $('loading').hidden = true;
  }
}

$('form').onsubmit = e => {
  e.preventDefault();
  let c = $('command').value.trim();
  if (c) {
    add('> ' + c);
    $('command').value = '';
    call('/api/turn', { session_id: sid, command: c });
  }
};

$('new').onclick = () => call('/api/new', { session_id: sid });
$('save').onclick = () => call('/api/save', { session_id: sid });
$('load').onclick = () => call('/api/load', { session_id: sid });

call('/api/new', { session_id: sid });
