fetch('Notion_Data.json')
  .then(response => response.json())
  .then(data => {
    const grid = document.getElementById('grid');

    const itemsArray = Object.values(data);
    itemsArray.sort((a, b) => Number(a.DateRanking) - Number(b.DateRanking));  // Order Array by DESC
    itemsArray.forEach(item => {
        const card = document.createElement('div');
        card.className = 'card';

        // CREATE IMAGE WRAPPER
        const imageWrappper = document.createElement('div');
        imageWrappper.className = 'card-image_wrapper';

        const img = document.createElement('img');  // Cover
        img.src = item.Cover;
        img.alt = item.Name;

        const hideText = document.createElement('div');  // Hidden Text underneath Cover
        hideText.className = 'card-hidden_text';
        hideText.textContent = item.Name;

        const imgBorder = document.createElement('div');
        imgBorder.className = 'card-border';

        const disText = document.createElement('div');  // Proceeding Text
        disText.className = 'card-display_text';
        disText.textContent = item.DisplayText || item.Name;

        imageWrappper.appendChild(imgBorder);
        imageWrappper.appendChild(img);
        imageWrappper.appendChild(hideText)
        card.appendChild(imageWrappper);  // Assembling Card
        card.appendChild(disText);



        card.addEventListener('click', () => {
          const isAlreadyOpen = card.classList.contains('revealed');

          // Close all cards
          document.querySelectorAll('.card.revealed').forEach(c => {
            c.classList.remove('revealed');
          });

          // Re-open only if it wasn't already open
          if (!isAlreadyOpen) {
            card.classList.add('revealed');
          }
        });

        grid.appendChild(card);  // Add to Grid
    });
})
.catch(err => console.error('Error loading JSON:', err));
