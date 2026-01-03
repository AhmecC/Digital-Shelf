// -------------------- HOUSEKEEPING -------------------- //
let notionData = null;
const Tiles = ['Library', 'Gaming', 'Watch', 'Gallery'];
let currentTileIndex = 0;




// -------------------- RETREIVE JSON -------------------- //
fetch('Notion_Data.json')
  .then(res => res.json())
  .then(data => {
    notionData = data;
    renderCurrentTile();
})
.catch(err => console.error(err));










// -------------------- RENDER PAGE -------------------- //
function renderCurrentTile() {
  const tileData = notionData[Tiles[currentTileIndex]];

  for (const DataSource in tileData) {
    const ds = tileData[DataSource]
    if (DataSource === "Main") {
      renderGrid(ds.DATA);}
    else if (DataSource === 'Secondary') {
      renderRadial(ds.DATA)}
    };
}




// -------------------- RENDER GRID -------------------- //
function renderGrid(data) {
    const grid = document.getElementById('grid');
    grid.innerHTML = '';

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

        const disText = document.createElement('div');  // Proceeding Text
        disText.className = 'card-display_text';
        disText.textContent = item.DisplayText || item.Name;

        imageWrappper.appendChild(img);
        imageWrappper.appendChild(hideText)
        card.appendChild(imageWrappper);  // Assembling Card
        card.appendChild(disText);



        card.addEventListener('click', () => {
          const isAlreadyOpen = card.classList.contains('revealed');

          document.querySelectorAll('.card.revealed').forEach(c => {
            c.classList.remove('revealed');
          });

          if (!isAlreadyOpen) {
            card.classList.add('revealed');
          }
        });

        grid.appendChild(card);  // Add to Grid
});}





// -------------------- RENDER RADIAL -------------------- //





// -------------------- PAGE NAVIGATION -------------------- //
document.getElementById('next-btn').addEventListener('click', () => {
  currentTileIndex = (currentTileIndex + 1) % Tiles.length;
  renderCurrentTile();
});

document.getElementById('prev-btn').addEventListener('click', () => {
  currentTileIndex = (currentTileIndex - 1 + Tiles.length) % Tiles.length;
  renderCurrentTile();
});
