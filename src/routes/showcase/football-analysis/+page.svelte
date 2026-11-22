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

<div class="football-content">
	<ShowcaseHeader icon={'sports_soccer'} title={'Football Analysis'} colour={'#ff4499'} />
	<div class="football-analysis-buttons">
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
	<div class="section-content">
		{#if activeTab === 'Video analysis'}
			<div class="video-player">
				{#if activeImage !== null}
					<img class="video-play" src={activeImage.link} alt={activeImage.alt} />
				{/if}

				{#if isLoading}
					<p class="loading-indicator" role="status">Loading video...</p>
				{/if}

				<div class="active-info">
					<h3>{activeImage.title}</h3>
					<p>{activeImage.desc}</p>
				</div>
			</div>
			<div class="video-list">
				{#each videos as video}
					{#if video.link !== activeImage.link}
						<div class="video-row">
							<button
								type="button"
								class="video-small"
								disabled={isLoading}
								onclick={() => {
									selectVideo(video);
								}}
							>
								<div class="video-info">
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
	.football-content {
		display: flex;
		flex-direction: column;
		width: 90dvw;
		height: 92dvh;
		min-height: 0;
		margin-inline: auto;
	}

	.football-analysis-buttons {
		display: flex;
		flex-direction: row;
		justify-content: center;
		margin: 1.5rem 0;
		gap: 1rem;
	}

	.football-analysis-buttons button {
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

	.football-analysis-buttons button:hover,
	.football-analysis-buttons button:focus-within,
	.football-analysis-buttons button.active {
		background-color: #ff4499;
		color: #0a002b;
	}

	.section-content {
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

	.video-player {
		position: relative;
		width: 70%;
		object-fit: fill;
		overflow-y: auto;
	}

	.video-player img {
		width: 100%;
		aspect-ratio: 1.7777 / 1;
		padding: 1rem;
		border-radius: 20px;
	}

	.loading-indicator {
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

	.active-info {
		margin-left: 1rem;
	}

	.video-list {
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

	.video-small {
		width: 100%;
		padding: 0;
		color: inherit;
		text-align: left;
		border: 0;
		cursor: pointer;
	}

	.video-row {
		display: flex;
		flex-direction: row;
		gap: 1rem;
	}

	.video-info h3,
	.video-info p {
		-webkit-line-clamp: 2;
		line-clamp: 2;
		overflow: hidden;
	}

	.video-info h3,
	.active-info h3 {
		font-family: 'Roboto Slab', 'Noto Sans', system-ui, sans-serif;
		font-weight: 700;
		margin-bottom: 0.5rem;
	}

	.video-info h3 {
		color: #f7768e;
		font-size: 1.6rem;
	}

	.active-info h3 {
		color: #00ffd2;
		font-size: 1.8rem;
	}

	.video-info p,
	.active-info p {
		color: #fff;
		font-family: 'Open Sans', system-ui, sans-serif;
		font-weight: 500;
	}

	.video-info p {
		font-size: 1rem;
	}

	.active-info p {
		font-size: 1.2rem;
	}
</style>
