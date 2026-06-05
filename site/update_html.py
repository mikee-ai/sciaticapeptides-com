import os
import re

html_path = 'index.html'
with open(html_path, 'r') as f:
    html = f.read()

# Replace header image
header_img_pattern = r'<div class="w-full h-\[400px\] rounded-xl bg-cover bg-center bg-no-repeat shadow-lg mt-6" data-alt="3D medical render of a human spine and sciatic nerve"[^>]*>[\s\S]*?</div>'

video_html = '''<div class="w-full rounded-xl overflow-hidden shadow-lg mt-6 bg-black">
    <video autoplay loop muted playsinline class="w-full h-auto max-h-[600px] object-cover">
        <source src="header-video.mp4" type="video/mp4">
        Your browser does not support the video tag.
    </video>
</div>'''

html = re.sub(header_img_pattern, video_html, html)

# Insert slider
slider_html = '''
<!-- Blueprint Slider -->
<div class="w-full max-w-4xl mx-auto mb-10 mt-8">
    <div class="relative w-full overflow-hidden rounded-xl border-2 border-slate-200 dark:border-slate-700 bg-white">
        <div class="flex transition-transform duration-300 ease-in-out" id="pdfSlider">
'''
for i in range(1, 17):
    num = str(i).zfill(2)
    slider_html += f'            <img src="pdf-slides/slide-{num}.jpg" class="w-full flex-shrink-0" alt="Slide {i}">\n'

slider_html += '''        </div>
        <div class="flex justify-center items-center gap-6 py-4 bg-slate-50 dark:bg-slate-800 border-t border-slate-200 dark:border-slate-700">
            <button onclick="prevSlide()" class="p-2 rounded-full bg-white dark:bg-slate-700 hover:bg-slate-200 dark:hover:bg-slate-600 text-slate-700 dark:text-slate-300 shadow-sm border border-slate-200 dark:border-slate-600 transition-colors">
                <span class="material-symbols-outlined">arrow_back</span>
            </button>
            <span id="slideIndicator" class="text-sm font-bold font-display text-slate-700 dark:text-slate-300">1 / 16</span>
            <button onclick="nextSlide()" class="p-2 rounded-full bg-white dark:bg-slate-700 hover:bg-slate-200 dark:hover:bg-slate-600 text-slate-700 dark:text-slate-300 shadow-sm border border-slate-200 dark:border-slate-600 transition-colors">
                <span class="material-symbols-outlined">arrow_forward</span>
            </button>
        </div>
    </div>
</div>
<script>
    let currentSlide = 0;
    const slides = document.querySelectorAll('#pdfSlider img');
    const totalSlides = slides.length;
    function updateCarousel() {
        document.getElementById('pdfSlider').style.transform = `translateX(-${currentSlide * 100}%)`;
        document.getElementById('slideIndicator').innerText = `${currentSlide + 1} / ${totalSlides}`;
    }
    function prevSlide() {
        if (currentSlide > 0) { currentSlide--; updateCarousel(); }
    }
    function nextSlide() {
        if (currentSlide < totalSlides - 1) { currentSlide++; updateCarousel(); }
    }
</script>
'''

insertion_pattern = r'(<p class="text-lg text-slate-600 dark:text-slate-400 font-display">The comprehensive, independent guide to understanding peptide therapy for nerve repair.</p>\s*</div>)'
if re.search(insertion_pattern, html):
    html = re.sub(insertion_pattern, r'\1\n' + slider_html, html)
else:
    print("Insertion point not found!")

with open(html_path, 'w') as f:
    f.write(html)
