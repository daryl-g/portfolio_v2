<script lang="ts">
	// Just a copy of the ShowcaseGrid component on the homepage,
	// but with a section directing to Blog
	import { resolve } from '$app/paths';

	// Lists of showcase images and properties
	import images from '#lib/data/home_showcase.json';
	import design_images from '#lib/data/design_images.json';

	// Custom component
	import Slideshow from '#lib/components/Slideshow.svelte';
</script>

<svelte:head>
	<link
		rel="icon"
		href="https://daryldao.com/wp-content/uploads/2024/12/cropped-dallc2b7e-2024-12-23-15.46.41-a-minimalist-site-icon-featuring-the-letter-d-in-a-cyberpunk-tokyo-night-theme.-the-letter-d-is-a-simple-bold-sans-serif-font-illuminated-in-neo.webp"
	/>
	<title>Showcase | Daryl Dao | Portfolio</title>
	<meta
		name="description"
		content="Welcome to a gallery of projects and companies that Daryl work on and for!"
	/>
	<link rel="canonical" href="https://daryldao.com/showcase" />

	<meta property="og:type" content="website" />
	<meta property="og:title" content="Showcase | Daryl Dao | Portfolio" />
	<meta
		property="og:description"
		content="Welcome to a gallery of projects and companies that Daryl work on and for!"
	/>
	<meta property="og:url" content="https://daryldao.com/showcase" />
</svelte:head>

<div class="many-square-thingies">
	{#each images.slice(0, 3) as work}
		<div class="{work.tag}-containing-thingy containing-thingies">
			<a href={resolve('/showcase/[tag]', { tag: work.tag })}>
				<div class="{work.tag}-curtain-but-not-a-curtain curtain-but-not-a-curtain">
					<span class="material-symbols-outlined" style="color:{work.colour}">{work.icon}</span>
					<p style="color:{work.colour}">{work.title}</p>
				</div>
				<img src={work.src} alt={work.alt} />
			</a>
		</div>
	{/each}
	<div class="graphic-design-containing-thingy containing-thingies">
		<a href={resolve('/showcase/graphic-design')}>
			<div class="graphic-design-curtain-but-not-a-curtain curtain-but-not-a-curtain">
				<span class="material-symbols-outlined" style="color:{images[3].colour}">
					{images[3].icon}
				</span>
				<p style="color:{images[3].colour}">{images[3].title}</p>
			</div>
			<Slideshow
				images={design_images['images']}
				ariaLabel={'Vizzes and graphics slideshow'}
				interval={5000}
			/>
		</a>
	</div>
	<div class="blogging-containing-thingy containing-thingies">
		<a href={resolve('/showcase/blogging')}>
			<div class="blogging-curtain-but-not-a-curtain curtain-but-not-a-curtain">
				<span class="material-symbols-outlined" style="color:#bb9af7">edit</span>
				<p style="color:#bb9af7">Blogging</p>
			</div>
			<img
				src="https://dgouilard5.wordpress.com/wp-content/uploads/2026/10/screenshot_20261023_150715-region.png"
				alt="The homepage of my blog Talking Tactics on Substack"
			/>
		</a>
	</div>
</div>

<style>
	.many-square-thingies {
		display: grid;
		gap: 1rem;
		padding: 1rem;
		width: 85dvw;
		margin-inline: auto;
	}

	/* Title overlay */
	.many-square-thingies > div {
		position: relative;
		border-radius: 20px;
	}

	.many-square-thingies > div > a {
		border-radius: inherit;
	}

	.many-square-thingies > div > a > div {
		position: absolute;
		inset: 0;
		z-index: 1;
		display: flex;
		flex-direction: column;
		align-items: center;
		justify-content: center;
		border-radius: inherit;
	}

	.many-square-thingies img {
		display: block;
		width: 100%;
		height: 100%;
		object-fit: cover;
		object-position: center;
		border-radius: inherit;
	}

	.many-square-thingies span {
		font-size: 5rem;
	}

	.many-square-thingies p {
		font-family: 'Roboto Slab', sans-serif;
		font-size: 2rem;
		font-weight: 500;
		text-align: center;
	}

	/* Only displays on hover */
	.many-square-thingies > div:hover > a > div,
	.many-square-thingies > div:focus-within > a > div {
		opacity: 1;
		visibility: visible;
		transition:
			opacity 180ms ease,
			visibility 0s;
	}

	/* Hover indication */
	.curtain-but-not-a-curtain {
		background-color: #0a002bcc;
	}

	.curtain-but-not-a-curtain:hover {
		border: 4px solid transparent;
	}

	/* Background gradient for individual overlays */
	.football-analysis-curtain-but-not-a-curtain {
		grid-area: football;
	}

	.data-science-curtain-but-not-a-curtain {
		grid-area: data;
	}

	.software-dev-curtain-but-not-a-curtain {
		grid-area: dev;
	}

	.graphic-design-curtain-but-not-a-curtain {
		grid-area: design;
	}

	.blogging-curtain-but-not-a-curtain {
		grid-area: blog;
	}

	.football-analysis-curtain-but-not-a-curtain:hover {
		border-color: #ff4499;
	}

	.data-science-curtain-but-not-a-curtain:hover {
		border-color: #ea7600;
	}

	.software-dev-curtain-but-not-a-curtain:hover {
		border-color: #13dbb7;
	}

	.graphic-design-curtain-but-not-a-curtain:hover {
		border-color: #05e0fc;
	}

	.blogging-curtain-but-not-a-curtain:hover {
		border-color: #bb96f7;
	}

	/* Responsive layout */
	@media (min-width: 768px) {
		.many-square-thingies {
			height: 94dvh;
			grid-template:
				'football data' 33%
				'dev design' 33%
				'blog blog' 33%
				/ 1fr 1fr;
		}

		.blogging-containing-thingy {
			grid-column: 1 / span 2;
		}
	}

	@media (max-width: 767px) {
		.many-square-thingies {
			display: flex;
			flex-direction: column;
			gap: 1rem;
		}

		.containing-thingies {
			aspect-ratio: 3 / 1;
		}

		.many-square-thingies span {
			font-size: 3rem;
		}

		.many-square-thingies p {
			font-size: 1.25rem;
		}
	}
</style>
