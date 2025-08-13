chrome.webRequest.onBeforeRequest.addListener(
  function(details) {
    const url = details.url;
    if (details.type !== 'main_frame' || !url.startsWith('http')) {
      return { cancel: false };
    }

    console.log(`Intercepted navigation to: ${url}`);
    fetch('http://127.0.0.1:8000/analyze', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json'
      },
      body: JSON.stringify({ url: url })
    })
    .then(response => response.json())
    .then(data => {
      console.log('Analysis from backend:', data);
      if (data.status === 'unsafe') {
        console.log(`Blocking unsafe URL: ${url}`);
        const blockPageUrl = chrome.extension.getURL('block.html') + '?url=' + encodeURIComponent(url);
        chrome.tabs.update(details.tabId, { url: blockPageUrl });
      }
    })
    .catch(error => {
      console.error('Error calling analysis API:', error);
    });
    return { cancel: false };
  },
  {
    urls: ["<all_urls>"]
  },
  ["blocking"]
);