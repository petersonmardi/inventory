// const categoryInput = document.getElementById('categoryInput');
// const subcategoryInput = document.getElementById('subcategoryInput');
// const categorySelect = document.getElementById('categorySelect');
// const subcategorySelect = document.getElementById('subcategorySelect');
// const categoryForm = document.getElementById('categoryForm');
// const productForm = document.getElementById('productForm');
// const tagInput = document.getElementById('tagInput');
// const tagPreview = document.getElementById('tagPreview');
// const variantContainer = document.getElementById('variantContainer');
// const addVariantBtn = document.getElementById('addVariantBtn');

// const categories = new Set();
// const subcategories = new Set();

// categoryForm.addEventListener('submit', (e) => {
//     e.preventDefault();
//     const category = categoryInput.value.trim();
//     const subcategory = subcategoryInput.value.trim();

//     if (category && !categories.has(category)) {
//         categories.add(category);
//         const opt = document.createElement('option');
//         opt.text = category;
//         categorySelect.add(opt);
//     }

//     if (subcategory && !subcategories.has(subcategory)) {
//         subcategories.add(subcategory);
//         const opt = document.createElement('option');
//         opt.text = subcategory;
//         subcategorySelect.add(opt);
//     }

//       categoryInput.value = '';
//       subcategoryInput.value = '';
//     });

//     tagInput.addEventListener('input', () => {
//       const tags = tagInput.value.split(',').map(tag => tag.trim()).filter(tag => tag.length > 0);
//       tagPreview.innerHTML = '';
//       tags.forEach(tag => {
//         const badge = document.createElement('span');
//         badge.className = 'badge bg-info tag-badge';
//         badge.innerText = tag;
//         tagPreview.appendChild(badge);
//       });
//     });

// function createVariantRow() {
//      const row = document.createElement('div');
//     row.className = 'row g-2 mb-2 variant-row';

//     row.innerHTML = `
//         <div class="col-md-4">
//           <input type="text" class="form-control" placeholder="Size (e.g., 250ml)">
//         </div>
//         <div class="col-md-3">
//           <input type="number" class="form-control" placeholder="Price">
//         </div>
//         <div class="col-md-3">
//           <input type="number" class="form-control" placeholder="Discount (%)">
//         </div>
//         <div class="col-md-2 d-flex align-items-center">
//           <button type="button" class="btn btn-danger btn-sm remove-variant">×</button>
//         </div>
//       `;

//     row.querySelector('.remove-variant').addEventListener('click', () => {
//         row.remove();
//       });

//         variantContainer.appendChild(row);
//     }

// addVariantBtn.addEventListener('click', createVariantRow);

// productForm.addEventListener('submit', (e) => {
//     e.preventDefault();
//       alert("Product saved! (This is just a UI. Connect to backend for full save.)");
//     });

// Initial variant row
// createVariantRow();

document.addEventListener('DOMContentLoaded', function() {
		const sidebar = document.getElementById('sidebar');
	    const sidebarToggle = document.getElementById('sidebarToggle')
		const changeIcon = document.getElementById('change-icon');
		
    
        sidebarToggle.addEventListener('click', function() {
			const hiddenEl = sidebar.classList.contains('hidden');
			
			sidebarToggle.classList.add('ms-2');
			
			hiddenEl ? sidebar.classList.remove('hidden') : sidebar.classList.add('hidden');
			
			sidebar.classList.contains('hidden') ? 
				changeIcon.className = 'bi bi-layout-sidebar' : changeIcon.className = 'bi bi-layout-sidebar-inset';
				});
	});