<script lang="ts">
	// Tabs list
	const tabs: string[] = ['Video analysis', 'Data analysis', 'Team & Player analysis'];
	let activeTab: string = $state(tabs[0]);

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
	import ShowcaseHeader from '#lib/components/showcase/ShowcaseHeader.svelte';
	import Divider from '#lib/components/Divider.svelte';
</script>

<div class="content-protecting-thingy">
	<ShowcaseHeader icon={'sports_soccer'} title={'Football Analysis'} colour={'#ff4499'} />
	<div class="press-click-thingys">
		{#each tabs as tab}
			<button
				type="button"
				role="tab"
				class:active={activeTab === tab}
				aria-selected={activeTab === tab}
				onclick={() => (activeTab = tab)}
			>
				<p>{tab}</p>
			</button>
		{/each}
	</div>
	<div class="still-the-content-protecting-thingy">
		{#if activeTab === 'Video analysis'}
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
		{:else if activeTab === 'Data analysis'}
			<p>Data analysis</p>
		{:else}
			<p>Team & Player analysis</p>
		{/if}
	</div>
</div>

<style>
	.content-protecting-thingy {
		display: flex;
		flex-direction: column;
		width: 90dvw;
		height: 92dvh;
		min-height: 0;
		margin-inline: auto;
	}

	.press-click-thingys {
		display: flex;
		flex-direction: row;
		justify-content: center;
		margin: 1.5rem 0;
		gap: 1rem;
	}

	.press-click-thingys button {
		display: flex;
		padding: 0.4rem 0.6rem;
		font-family: 'Roboto Slab', 'Noto Sans', system-ui, sans-serif;
		font-weight: 600;
		font-size: 1.3rem;
		color: #fff;
		border: 1px solid #ff4499;
		border-radius: 10px;
		cursor: pointer;
		transition:
			background-color 180ms ease,
			color 180ms ease;
	}

	.press-click-thingys button:hover,
	.press-click-thingys button:focus-within,
	.press-click-thingys button.active {
		background-color: #ff4499;
		color: #0a002b;
	}

	.still-the-content-protecting-thingy {
		display: flex;
		flex-direction: row;
		flex: 1;
		min-height: 0;
		gap: 1rem;
		padding: 1rem;
		overflow: hidden;
		background-color: #0a002bcc;
		border-radius: 20px;
	}

	.moving-images-thingy {
		position: relative;
		width: 70%;
		object-fit: fill;
		overflow-y: auto;
	}

	.moving-images-thingy img {
		width: 100%;
		aspect-ratio: 1.7777 / 1;
		padding: 1rem;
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
		width: 30%;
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
		font-size: 1.6rem;
	}

	.text-of-the-moving-images-thingy h3 {
		color: #00ffd2;
		font-size: 1.8rem;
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
		font-size: 1.2rem;
	}
</style>
