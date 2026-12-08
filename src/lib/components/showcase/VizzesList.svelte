<script lang="ts">
	import vizzes from '#lib/data/vizzes_list.json';
</script>

<div class="an-actual-museum">
	{#each vizzes as viz}
		<div class="framing-the-{viz.tag} frames-are-expensive">
			<div class="things-inside-the-frames">
				{#each viz.imgs as image}
					<img src={image.src} alt={image.alt} />
				{/each}
			</div>
			<h3>{viz.title}</h3>
			<p>{viz.desc}</p>
		</div>
	{/each}
</div>

<style>
	.frames-are-expensive {
		width: 100%;
		height: 100%;
	}

	.things-inside-the-frames {
		width: 100%;
		height: 100%;
		display: flex;
		flex-direction: row;
		overflow-y: auto;
	}

	.things-inside-the-frames img {
		width: auto;
		height: auto;
	}
</style>
