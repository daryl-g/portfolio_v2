<script lang="ts">
	let {
		src,
		alt
	}: {
		src: string;
		alt: string;
	} = $props();

	let imageZoomed = $state<boolean>(false);
	let imageDialog = $state<HTMLDialogElement | undefined>(undefined);

	function interactImage(interaction: boolean) {
		imageZoomed = interaction;
		if (interaction) imageDialog?.showModal();
		else imageDialog?.close();
	}
</script>

<button
	class="noway-the-images-are-clickable"
	type="button"
	aria-label="Shows image in original size"
	onclick={() => interactImage(true)}
>
	<img {src} {alt} />
</button>

<dialog bind:this={imageDialog} class="beeg-very-beeg-image" onclick={() => interactImage(false)}>
	{#if imageZoomed}
		<img {src} {alt} />
	{/if}
</dialog>

<style>
	.noway-the-images-are-clickable {
		width: fit-content;
		margin: 0;
		padding: 0;
		background: transparent;
		cursor: zoom-in;
	}

	.noway-the-images-are-clickable img {
		width: auto;
		height: auto;
		max-width: none;
		max-height: none;
	}

	.beeg-very-beeg-image {
		position: fixed;
		width: 100%;
		height: 100%;
		display: flex;
		justify-content: center;
		align-items: center;
		border: 0;
		cursor: zoom-out;
		background: none;
	}

	.beeg-very-beeg-image::backdrop {
		background: #000000cc;
	}

	.beeg-very-beeg-image img {
		display: block;
		width: 100%;
		height: 100%;
		object-fit: contain;
	}
</style>
