const http = require('http');

const server = http.createServer((req, res) => {
  res.setHeader('Content-Type', 'application/json');
  
  if (req.url === '/' && req.method === 'GET') {
    res.end(JSON.stringify({ app: 'WorkforceAIGhost', version: '3.0.0', status: 'running' }));
  }
  else if (req.url === '/health' && req.method === 'GET') {
    res.end(JSON.stringify({ health: 'ok' }));
  }
  else if (req.url === '/ping' && req.method === 'GET') {
    res.end(JSON.stringify({ ok: true }));
  }
  else if (req.url === '/cliq/webhook' && req.method === 'POST') {
    let body = '';
    
    req.on('data', chunk => {
      body += chunk.toString();
    });
    
    req.on('end', () => {
      try {
        const data = JSON.parse(body);
        const messageText = data.message?.text || '';
        const senderName = data.sender?.name || 'Unknown';
        
        // Your bot logic here
        let responseText = `You said: ${messageText}`;
        if (messageText.toLowerCase().includes('hello')) {
          responseText = `Hello ${senderName}! How can I help you?`;
        }
        
        res.end(JSON.stringify({ text: responseText }));
      } catch (error) {
        res.statusCode = 400;
        res.end(JSON.stringify({ error: 'Invalid JSON' }));
      }
    });
  }
  else {
    res.statusCode = 404;
    res.end(JSON.stringify({ error: 'Not found' }));
  }
});

const PORT = process.env.PORT || 3000;
server.listen(PORT, () => {
  console.log('Server running on port', PORT);
});