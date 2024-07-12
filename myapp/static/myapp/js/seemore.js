document.addEventListener('DOMContentLoaded', function() {
    let offset = 20;  // Starting point for loading more tools
    const loadMoreBtn = document.getElementById('load-more-btn');

    loadMoreBtn.addEventListener('click', function() {
        fetch(`/load-more-aitools/?offset=${offset}`)  // Correct URL
            .then(response => {
                if (!response.ok) {
                    throw new Error('Network response was not ok ' + response.statusText);
                }
                return response.json();
            })
            .then(data => {
                const container = document.getElementById('tool-cards-container');
                data.forEach(tool => {
                    const toolCard = document.createElement('div');
                    toolCard.className = 'col-lg-3 col-md-4 col-sm-6 mb-4';
                    toolCard.innerHTML = `
                        <div class="tool-card p-3">
                            <div class="d-flex align-items-center mb-3">
                                <img src="${tool.tool_image_url}" alt="Tool Logo" class="tool-logo">
                                <div class="ml-3">
                                    <div class="tool-name">${tool.tool_name}</div>
                                    <div class="tool-purpose">${tool.tool_purpose}</div>
                                    <div class="tool-description">${tool.description}</div>
                                </div>
                            </div>
                            <div class="install mt-3 d-flex justify-content-between align-items-center">
                                <span class="tool-category">${tool.category}</span>
                                <button class="visit-btn" onclick="window.location.href='${tool.tool_url}'">Visit</button>
                            </div>
                        </div>`;
                    container.appendChild(toolCard);
                });
                offset += 15;  // Update offset for the next set of tools
                if (data.length < 15) {
                    loadMoreBtn.style.display = 'none';  // Hide button if no more tools to load
                }
            })
            .catch(error => {
                console.error('Error:', error);
            });
    });
});
