<script lang="ts">
	// This showcase grid is a merger between the ShowcaseCarousel and OccupationsList components
	// after I realised they can be a single component while still serving multiple purposes.

	// Lists of showcase images and properties
	import images from '#lib/data/home_showcase.json';
	import design_images from '#lib/data/design_images.json';

	// Custom component
	import Slideshow from '#lib/components/Slideshow.svelte';
</script>

<div class="showcase-grid">
	{#each images.slice(0, 3) as work}
		<div class="{work.tag}-showcase-component showcase-component">
			<a href="/showcase/{work.tag}">
				<div class="{work.tag}-showcase-overlay showcase-overlay">
					<span class="material-symbols-outlined" style="color:{work.colour}">{work.icon}</span>
					<p style="color:{work.colour}">{work.title}</p>
				</div>
				<img src={work.src} alt={work.alt} />
			</a>
		</div>
	{/each}
	<div class="graphic-design-showcase-component showcase-component">
		<a href="/showcase/graphic-design">
			<div class="graphic-design-showcase-overlay showcase-overlay">
				<span class="material-symbols-outlined" style="color:{images[3].colour}"
					>{images[3].icon}</span
				>
				<p style="color:{images[3].colour}">{images[3].title}</p>
			</div>
			<Slideshow
				images={design_images['images']}
				ariaLabel={'Vizzes and graphics slideshow'}
				interval={5000}
			/>
		</a>
	</div>
</div>

<style>
	.showcase-grid {
		display: grid;
		gap: 1rem;
		padding: 1rem;
		width: 100%;
		height: 100%;
	}

	/* Title overlay */
	.showcase-grid > div {
		position: relative;
		border-radius: 20px;
	}

	.showcase-grid > div > a {
		border-radius: inherit;
	}

	.showcase-grid > div > a > div {
		position: absolute;
		inset: 0;
		z-index: 1;
		display: flex;
		flex-direction: column;
		align-items: center;
		justify-content: center;
		border-radius: inherit;
	}

	.showcase-grid img {
		display: block;
		width: 100%;
		height: 100%;
		object-fit: cover;
		object-position: center;
		border-radius: inherit;
	}

	.showcase-grid span {
		font-size: 5rem;
	}

	.showcase-grid p {
		font-family: 'Roboto Slab', sans-serif;
		font-size: 2rem;
		font-weight: 500;
		text-align: center;
	}

	/* Only displays on hover */
	.showcase-grid > div:hover > a > div,
	.showcase-grid > div:focus-within > a > div {
		opacity: 1;
		visibility: visible;
		transition:
			opacity 180ms ease,
			visibility 0s;
	}

	/* Hover indication */
	.showcase-component:hover,
	.showcase-component:focus-within {
		width: 90%;
		height: 90%;
		margin-inline: auto;
	}

	.showcase-overlay {
		background-color: #0a002bcc;
	}

	.showcase-overlay:hover {
		border: 2px solid transparent;
	}

	/* Background gradient for individual overlays */
	.football-analysis-showcase-overlay {
		grid-area: football;
	}

	.data-science-showcase-overlay {
		grid-area: data;
	}

	.software-dev-showcase-overlay {
		grid-area: dev;
	}

	.graphic-design-showcase-overlay {
		grid-area: design;
	}

	.football-analysis-showcase-overlay:hover {
		border-color: #ff4499;
	}

	.data-science-showcase-overlay:hover {
		border-color: #ea7600;
	}

	.software-dev-showcase-overlay:hover {
		border-color: #13dbb7;
	}

	.graphic-design-showcase-overlay:hover {
		border-color: #05e0fc;
	}

	/* Responsive layout */
	@media (min-width: 768px) {
		.showcase-grid {
			grid-template:
				'football data' 49%
				'dev design' 49%
				/ 1fr 1fr;
		}
	}

	@media (min-width: 1280px) {
		.showcase-overlay {
			visibility: hidden;
		}
	}

	@media (max-width: 767px) {
		.showcase-grid {
			grid-template:
				'football' 24%
				'data' 24%
				'dev' 24%
				'design' 24%
				/ auto;
		}
		.showcase-grid span {
			font-size: 3rem;
		}

		.showcase-grid p {
			font-size: 1.25rem;
		}
	}
</style>
