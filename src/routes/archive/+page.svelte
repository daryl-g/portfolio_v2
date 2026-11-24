<script lang="ts">
	// List of images for the slideshow
	import images from '#lib/data/archive_imgs.json';
	const reversedImages = [...images].reverse();

	// Variables to control selected image
	let selectedIndex: number = $state(0);
	let selectedImage = $derived(reversedImages[selectedIndex]);
</script>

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
		height: 90dvh;
		margin-top: 3rem;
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
		display: flex;
		flex-direction: column;
		justify-content: space-around;
		position: absolute;
		inset: 0 auto 0 1rem;
		z-index: 2;
		margin-left: 1.5rem;
	}

	.a-metaphor-for-time {
		position: absolute;
		inset: 0;
		pointer-events: none;
	}

	.a-metaphor-for-time hr {
		width: 4px;
		height: 100%;
		margin: 5% auto;
		border: 0;
		background: #bb9af7;
	}

	.flashbacks button {
		position: relative;
		z-index: 1;
		display: flex;
		flex-direction: column;
		align-items: center;
		padding: 0.4rem;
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

	.flashbacks p {
		font-family: 'Open Sans', system-ui, sans-serif;
		font-style: italic;
	}

	.supposed-to-be-spinning-thingy {
		position: absolute;
		inset: 0;
		z-index: 0;
		padding: 0;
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

	@media (prefers-reduced-motion: reduce) {
		.supposed-to-be-spinning-thingy img {
			transition: none;
		}
	}

	.some-words-from-our-sponsor {
		position: absolute;
		right: 1.5rem;
		bottom: 1.5rem;
		z-index: 1;
		max-width: min(36rem, 70%);
		padding: 1rem;
		color: white;
		background: rgb(10 0 43 / 75%);
		border-radius: 8px;
	}
</style>
