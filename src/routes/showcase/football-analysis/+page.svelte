<script lang="ts">
	// Tabs list
	const tabs: string[] = ['Video analysis', 'Data analysis', 'Team & Player analysis'];
	let activeTab: string = $state(tabs[0]);

	// Custom component
	import ShowcaseHeader from '#lib/components/showcase/ShowcaseHeader.svelte';
	import VideoPlayer from '#lib/components/showcase/VideoPlayer.svelte';
	import Expander from '#lib/components/Expander.svelte';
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
			<VideoPlayer />
		{:else if activeTab === 'Data analysis'}
			<Expander header={'Data analysis'}>
				<p>Blah</p>
			</Expander>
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
		flex-direction: column;
		flex: 1;
		min-height: 0;
		gap: 1rem;
		padding: 1rem;
		overflow: hidden;
		background-color: #0a002bcc;
		border-radius: 20px;
	}

	@media (min-width: 1024px) {
		.still-the-content-protecting-thingy {
			flex-direction: row;
		}
	}
</style>
