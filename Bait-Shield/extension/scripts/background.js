chrome.webRequest.onBeforeRequest.addListener(
  function(details) {
    const url = details.url;

    // We don't want to analyze requests for images, css, etc. or non-http requests
    if (details.type !== 'main_frame' || !url.startsWith('http')) {
      return { cancel: false };
    }

    console.log(`Intercepted navigation to: ${url}`);

    // Call our backend API to analyze the URL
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
        // Redirect the tab to our custom block page
        const blockPageUrl = chrome.extension.getURL('block.html') + '?url=' + encodeURIComponent(url);
        chrome.tabs.update(details.tabId, { url: blockPageUrl });
      }
    })
    .catch(error => {
      console.error('Error calling analysis API:', error);
      // Failsafe: if the backend is down, let the request through.
      // In a real product, you might want a different behavior.
    });

    // This part is tricky. Because fetch is asynchronous, we can't block here directly.
    // The redirect in the .then() block handles the blocking.
    // For this proof-of-concept, we let the request hang momentarily until fetch completes.
    return { cancel: false };
  },
  {
    urls: ["<all_urls>"]
  },
  ["blocking"]
);