<script lang="ts">
	import type { Snippet } from 'svelte';

	// Expander props
	let {
		header = 'Expander',
		subheader = '',
		icon = '',
		nativeScroll = false,
		bgColour = '#fff',
		headerColour = '#000',
		subheaderColour = '#c0c0c0',
		children
	}: {
		header?: string;
		subheader?: string;
		icon?: string;
		nativeScroll?: boolean;
		bgColour?: string;
		headerColour?: string;
		subheaderColour?: string;
		children?: Snippet;
	} = $props();

	// Check expander state
	let expanded: boolean = $state(false);
</script>

<div
	class="folding-expanding-thingy"
	style:--header-colour={headerColour}
	style:--subheader-colour={subheaderColour}
	style:--bg-colour={bgColour}
>
	<button
		type="button"
		class="fancy-pressing-thingy"
		aria-expanded={expanded}
		aria-controls="many-things-below"
		onclick={() => (expanded = !expanded)}
	>
		<div class="big-text-that-describes-the-thing">
			{#if icon}
				<span class="material-symbols-outlined">{icon}</span>
			{/if}
			<h1>{header}</h1>
			{#if subheader}
				<h2>{subheader}</h2>
			{/if}
		</div>
		{#if !expanded}
			<span class="material-symbols-outlined">arrow_drop_down</span>
		{:else}
			<span class="material-symbols-outlined">arrow_drop_up</span>
		{/if}
	</button>

	{#if expanded && children}
		<div
			id="many-things-below"
			class="many-things-below"
			class:expanded
			class:native-scroll={nativeScroll}
		>
			{@render children()}
		</div>
	{/if}
</div>

<style>
	.folding-expanding-thingy {
		width: 100%;
		height: fit-content;
	}

	.folding-expanding-thingy button {
		width: 100%;
		display: flex;
		flex-direction: row;
		justify-content: space-between;
		padding: 0.5rem 0.8rem;
		cursor: pointer;
		background: linear-gradient(45deg, var(--bg-colour) 0%, transparent 40%);
		border: 1px solid #3d3d3d;
		border-radius: 10px;
		transition:
			background-color 300ms ease,
			background 300ms ease;
	}

	.folding-expanding-thingy button[aria-expanded='true'] {
		background-color: var(--bg-colour);
		border: none;
		border-bottom-left-radius: 0;
		border-bottom-right-radius: 0;
	}

	.big-text-that-describes-the-thing {
		display: flex;
		flex-direction: row;
		gap: 0.7rem;
	}

	.big-text-that-describes-the-thing h1 {
		color: var(--header-colour);
		font-family: 'Roboto Slab', 'Noto Sans', system-ui, sans-serif;
		font-weight: 700;
		font-size: 1.3rem;
	}

	.big-text-that-describes-the-thing h2 {
		align-self: flex-end;
		margin-bottom: 0.2rem;
		color: var(--subheader-colour);
		font-family: 'Open Sans', system-ui, sans-serif;
		font-weight: 600;
		font-size: 0.8rem;
	}

	.fancy-pressing-thingy span {
		color: #fff;
		font-size: 2rem;
	}

	.many-things-below {
		padding: 0.5rem 0.8rem;
		border: 1px solid #3d3d3d;
		border-top: none;
		border-bottom-left-radius: 10px;
		border-bottom-right-radius: 10px;
		font-family: 'Open Sans', system-ui, sans-serif;
	}

	.many-things-below.native-scroll {
		min-height: 0;
		max-height: 60dvh;
		overflow-y: auto;
	}
</style>
