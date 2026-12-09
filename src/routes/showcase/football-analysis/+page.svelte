<script lang="ts">
	// Tabs list
	const tabs: {
		label: string;
		id: string;
		icon: string;
	}[] = [
		{ label: 'Video analysis', id: 'video-analysis', icon: 'video_library' },
		{ label: 'Data analysis', id: 'data-analysis', icon: 'analytics' },
		{ label: 'Data visualisations', id: 'data-visualisation', icon: 'full_stacked_bar_chart' },
		{ label: 'Team & Player analysis', id: 'team-player-analysis', icon: 'groups' }
	];
	let activeTab: string = $state(tabs[0].label);

	// Svelte transition
	import { fly } from 'svelte/transition';

	// Custom component
	import ShowcaseHeader from '#lib/components/showcase/ShowcaseHeader.svelte';
	import ProjectsList from '#lib/components/showcase/ProjectsList.svelte';
	import VideoPlayer from '#lib/components/showcase/VideoPlayer.svelte';
	import VizzesList from '#lib/components/showcase/VizzesList.svelte';
	import PDFReader from '#lib/components/showcase/PDFReader.svelte';
</script>

<svelte:head>
	<link
		rel="icon"
		href="https://daryldao.com/wp-content/uploads/2024/12/cropped-dallc2b7e-2024-12-23-15.46.41-a-minimalist-site-icon-featuring-the-letter-d-in-a-cyberpunk-tokyo-night-theme.-the-letter-d-is-a-simple-bold-sans-serif-font-illuminated-in-neo.webp"
	/>
	<title>Football Analysis | Daryl Dao | Portfolio</title>
	<meta
		name="description"
		content="From a passionate football fan, Daryl has made a career for himself as a football analyst specialising in video and data analysis."
	/>
	<link rel="canonical" href="https://daryldao.com/showcase/football-analysis" />

	<meta property="og:type" content="website" />
	<meta property="og:title" content="Football Analysis | Daryl Dao | Portfolio" />
	<meta
		property="og:description"
		content="From a passionate football fan, Daryl has made a career for himself as a football analyst specialising in video and data analysis."
	/>
	<meta property="og:url" content="https://daryldao.com/showcase/football-analysis" />
</svelte:head>

<div class="content-protecting-thingy">
	<ShowcaseHeader icon={'sports_soccer'} title={'Football Analysis'} colour={'#ff4499'} />
	<div class="press-click-thingys">
		{#each tabs as tab}
			<button
				type="button"
				role="tab"
				class:active={activeTab === tab.label}
				aria-selected={activeTab === tab.label}
				onclick={() => (activeTab = tab.label)}
			>
				<span class="material-symbols-outlined">{tab.icon}</span>
				<p>{tab.label}</p>
			</button>
		{/each}
	</div>
	<div class="still-the-content-protecting-thingy">
		{#if activeTab === 'Video analysis'}
			<div
				class="video-analysis-fancy-moving fancy-moving"
				in:fly={{ x: 100 }}
				out:fly={{ x: -100 }}
			>
				<VideoPlayer />
			</div>
		{:else if activeTab === 'Data analysis'}
			<div
				class="data-analysis-fancy-moving fancy-moving"
				in:fly={{ x: 100 }}
				out:fly={{ x: -100 }}
			>
				<ProjectsList />
			</div>
		{:else if activeTab === 'Data visualisations'}
			<div
				class="data-visualisations-fancy-moving fancy-moving"
				in:fly={{ x: 100 }}
				out:fly={{ x: -100 }}
			>
				<VizzesList />
			</div>
		{:else if activeTab === 'Team & Player analysis'}
			<div
				class="team-player-analysis-fancy-moving fancy-moving"
				in:fly={{ x: 100 }}
				out:fly={{ x: -100 }}
			>
				<PDFReader />
			</div>
		{/if}
	</div>
</div>

<style>
	.content-protecting-thingy {
		display: flex;
		flex-direction: column;
		width: 90dvw;
		height: 92dvh;
		box-sizing: border-box;
		min-height: 0;
		margin-inline: auto;
	}

	.press-click-thingys {
		display: flex;
		flex-direction: row;
		justify-content: center;
		align-items: center;
		margin: 1.5rem 0;
		gap: 1rem;
	}

	.press-click-thingys button {
		width: 100%;
		display: flex;
		flex-direction: row;
		gap: 0.5rem;
		padding: 0.4rem 0.6rem;
		font-family: 'Roboto Slab', 'Noto Sans', system-ui, sans-serif;
		font-weight: 600;
		justify-content: center;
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

	.press-click-thingys button > span {
		font-size: 1.7rem;
	}

	.press-click-thingys button > p {
		display: none;
		visibility: hidden;
		font-size: clamp(1rem, 1.3dvw, 1.3rem);
	}

	.still-the-content-protecting-thingy {
		display: flex;
		flex-direction: column;
		flex: 1;
		min-height: 0;
		gap: 1rem;
		padding: 1rem;
		background-color: #0a002bcc;
		border-radius: 20px;
		overflow-y: auto;
	}

	.fancy-moving {
		width: 100%;
		display: flex;
		flex-direction: column;
	}

	.video-analysis-fancy-moving {
		height: 100%;
		overflow: hidden;
	}

	/* Responsive layout */
	@media (min-width: 1024px) {
		.fancy-moving,
		.still-the-content-protecting-thingy {
			flex-direction: row;
		}
	}

	@media (min-width: 760px) {
		.press-click-thingys button > p {
			display: flex;
			visibility: visible;
		}
	}

	@media (max-width: 480px) {
		.content-protecting-thingy {
			height: calc(120dvh - 1rem);
		}
	}
</style>
