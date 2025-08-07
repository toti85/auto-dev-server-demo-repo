const http = require('http');
const port = 3000;

const server = http.createServer((req, res) => {
  res.writeHead(200, {'Content-Type': 'application/json'});
  res.end(JSON.stringify({
    message: '🎯 AUTO-DEV-SERVER DEMO WORKING!',
    framework: 'Node.js',
    detectedBy: 'auto-dev-server module',
    status: 'Professional demo completed',
    author: 'Toti85',
    port: port,
    timestamp: new Date().toISOString()
  }, null, 2));
});

server.listen(port, () => {
  console.log('🚀 Node.js demo server running on port ' + port);
  console.log('✅ Auto-detected and started by auto-dev-server module!');
});
