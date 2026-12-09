<script lang="ts">
	// List of images for the slideshow
	import images from '#lib/data/archive_imgs.json';
	const reversedImages = [...images].reverse();

	// Variables to control selected image
	let selectedIndex: number = $state(0);
	let selectedImage = $derived(reversedImages[selectedIndex]);
</script>

<svelte:head>
	<link
		rel="icon"
		href="https://daryldao.com/wp-content/uploads/2024/12/cropped-dallc2b7e-2024-12-23-15.46.41-a-minimalist-site-icon-featuring-the-letter-d-in-a-cyberpunk-tokyo-night-theme.-the-letter-d-is-a-simple-bold-sans-serif-font-illuminated-in-neo.webp"
	/>
	<title>Archive | Daryl Dao | Portfolio</title>
	<meta
		name="description"
		content="Take a look at how Daryl's portfolio came to be and the designs that were considered before the current website was made!"
	/>
	<link rel="canonical" href="https://daryldao.com/archive" />

	<meta property="og:type" content="website" />
	<meta property="og:title" content="Archive | Daryl Dao | Portfolio" />
	<meta
		property="og:description"
		content="Take a look at how Daryl's portfolio came to be and the designs that were considered before the current website was made!"
	/>
	<meta property="og:url" content="https://daryldao.com/archive" />
</svelte:head>

<div class="a-throwback-in-time">
	<nav class="flashbacks" aria-label="Portfolio versions">
		<div class="a-metaphor-for-time" aria-hidden="true"><hr /></div>

		{#each reversedImages as image, index}
			<button
				type="button"
				class:active={selectedIndex === index}
				aria-label={`Show portfolio version ${image.version} from ${image.year}`}
				aria-current={selectedIndex === index ? 'step' : undefined}
				onclick={() => (selectedIndex = index)}
			>
				<h2>{image.year}</h2>
				<p>v{image.version}</p>
			</button>
		{/each}
	</nav>

	<div class="supposed-to-be-spinning-thingy" aria-live="polite">
		{#each reversedImages as image, index}
			<img
				class:active={selectedIndex === index}
				src={image.link}
				alt={image.alt}
				aria-hidden={selectedIndex !== index}
			/>
		{/each}
		<div class="some-words-from-our-sponsor">
			<h2>Version {selectedImage.version} · {selectedImage.year}</h2>
			<p>{selectedImage.desc}</p>
		</div>
	</div>
</div>

<style>
	.a-throwback-in-time {
		display: flex;
		position: relative;
		isolation: isolate;
		overflow: hidden;
		width: 85dvw;
		height: fit-content;
		min-height: 70dvh;
		margin-top: 1.5rem;
		margin-inline: auto;
		justify-content: space-between;
		background-color: #0a002bcc;
		border-radius: 20px;
	}

	.a-throwback-in-time h2 {
		font-family: 'Roboto Slab', 'Noto Sans', system-ui, sans-serif;
		font-weight: 600;
		font-size: 1.5rem;
	}

	.flashbacks {
		position: absolute;
		inset: 0 auto 0 1rem;
		z-index: 2;
		display: flex;
		flex-direction: row;
		justify-content: space-around;
		width: calc(100% - 2rem);
		overflow-x: auto;
		scrollbar-width: none;
	}

	.flashbacks::-webkit-scrollbar {
		width: 0px;
		background: transparent;
	}

	.a-metaphor-for-time {
		position: absolute;
		inset: 0;
		pointer-events: none;
	}

	.a-metaphor-for-time hr {
		width: 100%;
		height: 4px;
		margin: 5% auto;
		border: 0;
		background: #bb9af7;
	}

	.flashbacks button {
		position: relative;
		z-index: 1;
		height: fit-content;
		display: flex;
		flex-direction: column;
		align-items: center;
		padding: clamp(0.25rem, 1dvw, 0.4rem);
		border: 1px solid #bb9af7;
		border-radius: 6px;
		color: #fff;
		background: #0a002b;
		cursor: pointer;
	}

	.flashbacks button.active {
		color: #0a002b;
		background: #bb9af7;
	}

	.flashbacks h2 {
		font-size: clamp(1rem, 2dvw, 1.5rem);
		white-space: nowrap;
	}

	.flashbacks p {
		font-family: 'Open Sans', system-ui, sans-serif;
		font-style: italic;
		font-size: clamp(0.8rem, 2dvw, 1.2rem);
	}

	.supposed-to-be-spinning-thingy {
		position: absolute;
		inset: 0;
		z-index: 0;
	}

	.supposed-to-be-spinning-thingy img {
		position: absolute;
		inset: 0;
		width: 100%;
		height: 100%;
		object-fit: contain;
		opacity: 0;
		transition: opacity 700ms ease;
	}

	.supposed-to-be-spinning-thingy img.active {
		opacity: 1;
	}

	.some-words-from-our-sponsor {
		position: absolute;
		right: 1.5rem;
		bottom: 0;
		z-index: 1;
		padding: 1rem;
		color: #fff;
		font-size: clamp(0.8rem, 2dvw, 1rem);
		background: rgb(10 0 43 / 75%);
		border-radius: 8px;
	}

	@media (prefers-reduced-motion: reduce) {
		.supposed-to-be-spinning-thingy img {
			transition: none;
		}
	}

	@media (min-width: 1024px) {
		.a-throwback-in-time {
			height: 90dvh;
		}

		.flashbacks {
			flex-direction: column;
			width: fit-content;
		}

		.a-metaphor-for-time hr {
			width: 4px;
			height: 100%;
			margin: 5% auto;
			border: 0;
			background: #bb9af7;
		}

		.some-words-from-our-sponsor {
			bottom: 1.5rem;
			margin: 0;
			max-width: min(36rem, 80%);
		}
	}
</style>
