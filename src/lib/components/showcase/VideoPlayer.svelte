<script lang="ts">
	// Active image
	let activeImage: {
		link: string;
		alt: string;
		title: string;
		desc: string;
	} = $state(videos[0]);

	// Loading component
	let isLoading: boolean = $state(false);

	async function selectVideo(video: (typeof videos)[number]) {
		isLoading = true;

		const preload = new Image();
		preload.src = video.link;

		try {
			await preload.decode();
			activeImage = video;
		} finally {
			isLoading = false;
		}
	}

	// List of analysis GIFs
	import videos from '#lib/data/video_analysis.json';

	// Custom component
	import Divider from '#lib/components/Divider.svelte';
</script>

<div class="moving-images-thingy">
	{#if activeImage !== null}
		<img class="actual-moving-images-thingy" src={activeImage.link} alt={activeImage.alt} />
	{/if}

	{#if isLoading}
		<p class="uhh-disassociation" role="status">Loading video...</p>
	{/if}

	<div class="text-of-the-moving-images-thingy">
		<h3>{activeImage.title}</h3>
		<p>{activeImage.desc}</p>
	</div>
</div>
<div class="so-many-moving-images-thingy">
	{#each videos as video}
		{#if video.link !== activeImage.link}
			<div class="a-single-moving-images-thingy">
				<button
					type="button"
					class="pressing-the-moving-images-thingy"
					disabled={isLoading}
					onclick={() => {
						selectVideo(video);
					}}
				>
					<div class="text-of-the-suggested-moving-images-thingy">
						<h3>{video.title}</h3>
						<p>{video.desc}</p>
					</div>
				</button>
			</div>
			<Divider
				startColor={'#c0c0c01a'}
				middleColor={'#c0c0c01a'}
				endColor={'#c0c0c01a'}
				thickness={'2px'}
			/>
		{/if}
	{/each}
</div>

<style>
	.moving-images-thingy {
		position: relative;
		object-fit: fill;
	}

	.moving-images-thingy img {
		width: 100%;
		padding: 0.5rem;
		border-radius: 20px;
	}

	.uhh-disassociation {
		position: absolute;
		inset: 0;
		z-index: 1;
		display: grid;
		place-items: center;
		margin: 0;
		color: white;
		background: #00000080;
		border-radius: 20px;
	}

	.text-of-the-moving-images-thingy {
		margin-left: 1rem;
	}

	.so-many-moving-images-thingy {
		display: flex;
		flex-direction: column;
		min-width: 0;
		min-height: 0;
		gap: 1rem;
		margin-top: 1rem;
		margin-right: 0.5rem;
		overflow-y: auto;
	}

	.pressing-the-moving-images-thingy {
		width: 100%;
		padding: 0;
		color: inherit;
		text-align: left;
		border: 0;
		cursor: pointer;
	}

	.a-single-moving-images-thingy {
		display: flex;
		flex-direction: row;
		gap: 1rem;
	}

	.text-of-the-suggested-moving-images-thingy h3,
	.text-of-the-suggested-moving-images-thingy p {
		-webkit-line-clamp: 2;
		line-clamp: 2;
		overflow: hidden;
	}

	.text-of-the-suggested-moving-images-thingy h3,
	.text-of-the-moving-images-thingy h3 {
		font-family: 'Roboto Slab', 'Noto Sans', system-ui, sans-serif;
		font-weight: 700;
		margin-bottom: 0.5rem;
	}

	.text-of-the-suggested-moving-images-thingy h3 {
		color: #f7768e;
		font-size: 1.2rem;
	}

	.text-of-the-moving-images-thingy h3 {
		color: #00ffd2;
		font-size: 1.2rem;
	}

	.text-of-the-suggested-moving-images-thingy p,
	.text-of-the-moving-images-thingy p {
		color: #fff;
		font-family: 'Open Sans', system-ui, sans-serif;
		font-weight: 500;
	}

	.text-of-the-suggested-moving-images-thingy p {
		font-size: 1rem;
	}

	.text-of-the-moving-images-thingy p {
		font-size: 1rem;
	}

	@media (min-width: 1024px) {
		.moving-images-thingy {
			width: 70%;
			overflow-y: auto;
		}

		.moving-images-thingy img {
			aspect-ratio: 1.7777 / 1;
			padding: 1rem;
		}

		.so-many-moving-images-thingy {
			width: 30%;
		}

		.text-of-the-suggested-moving-images-thingy h3 {
			font-size: 1.6rem;
		}

		.text-of-the-moving-images-thingy h3 {
			font-size: 1.8rem;
		}

		.text-of-the-suggested-moving-images-thingy p {
			font-size: 1rem;
		}

		.text-of-the-moving-images-thingy p {
			font-size: 1.2rem;
		}
	}
</style>
