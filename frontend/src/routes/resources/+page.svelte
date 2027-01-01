<script lang="ts">
	import { onMount } from 'svelte';
	import { apiGet } from '#lib/api';

	type Resource = {
		slug: string;
		title: string;
		description: string;
		resource_type_label: string;
		author: string | null;
	};

	let items = $state<Resource[]>([]);
	let error = $state('');

	onMount(async () => {
		try {
			const data = await apiGet<{ items: Resource[] }>('/resources');
			items = data.items;
		} catch (err) {
			error = err instanceof Error ? err.message : 'Unable to load resources.';
		}
	});
</script>

<section class="page">
	<p class="eyebrow">Library</p>
	<h1 class="mt-4 text-5xl md:text-6xl">Learning resources</h1>
	<p class="lede">Worksheets, guides, and classroom kits for teachers and families.</p>
	{#if error}<p class="mt-8 text-red-700">{error}</p>{/if}
	<div class="mt-10 grid gap-5 md:grid-cols-2">
		{#each items as item}
			<a href={`/resources/${item.slug}`} class="card card-hover p-6">
				<p class="eyebrow">{item.resource_type_label}</p>
				<h2 class="mt-4 text-2xl">{item.title}</h2>
				<p class="mt-3 text-navy/70">{item.description}</p>
			</a>
		{/each}
	</div>
</section>
